# DynamoDB Roadmap — Floci + Terraform + boto3

Five phases. Each has a hands-on checklist (Floci + Terraform + boto3) and a "defend it" checkpoint — a question you should be able to answer out loud, unaided, before moving on.

---

## Phase 1 — Local environment & primitives (2–3 days)

**Hands-on:**

- [x] Get Floci running as your DynamoDB endpoint
- [x] Confirm `aws dynamodb list-tables --endpoint-url <floci>` works from CLI
- [ ] Confirm the same works from boto3
- [x] Write a minimal Terraform module: `aws_dynamodb_table`, on-demand billing, single partition key
- [x] Apply the Terraform module against Floci
- [ ] `put_item` via boto3
- [ ] `get_item` via boto3
- [ ] `update_item` via boto3 using `UpdateExpression` (not full overwrites)
- [ ] `delete_item` via boto3

**Core concepts:**

- [ ] Partition key vs. sort key, and how the partition key hash determines physical placement
- [ ] Item size limit (400KB), attribute types
- [ ] Why DynamoDB is schemaless _per item_ but not schemaless _per access pattern_
- [ ] On-demand vs. provisioned capacity — cost/throughput tradeoffs

**Defend it:** "Why does DynamoDB force you to design the schema around queries instead of around entities, unlike a relational DB?"

---

## Phase 2 — Indexing & query patterns (3–4 days)

**Hands-on:**

- [ ] Add a GSI to your Phase 1 table via Terraform
- [ ] Add an LSI to your Phase 1 table via Terraform
- [ ] Run `query` vs `scan` in boto3 on identical data
- [ ] Compare consumed capacity units between the two
- [ ] Implement pagination correctly (`LastEvaluatedKey` / `ExclusiveStartKey`), not just single-page reads

**Core concepts:**

- [ ] GSI vs LSI: eventual vs strong consistency
- [ ] GSI vs LSI: ability to add/remove after table creation
- [ ] GSI vs LSI: separate throughput
- [ ] Sparse indexes as a filtering technique
- [ ] Why `scan` is close to an anti-pattern at production scale

**Defend it:** "You need to support three different access patterns on one entity. Walk me through how you'd decide between multiple GSIs vs. denormalizing into a single-table design."

---

## Phase 3 — Single-table design (the architect-differentiating phase — spend real time here)

**Hands-on:**

- [ ] List every access pattern your feature flag system needs, before touching schema
- [ ] Redesign the feature flag data model (flags, environments, rollout rules, audit history) as a single table using generic `PK`/`SK` attributes
- [ ] Model at least one many-to-many relationship in that table
- [ ] Model at least one hierarchical relationship (adjacency list pattern)
- [ ] Write the Terraform for the multi-GSI table
- [ ] Write the boto3 access layer for 4–5 access patterns off that one table

**Core concepts:**

- [ ] Item collections
- [ ] Overloading keys
- [ ] Composite sort keys for range queries (e.g. `STATUS#ACTIVE#2026-08-13`)
- [ ] The access-pattern-first design process (NoSQL Workbench style)
- [ ] Where single-table design actively hurts you — team ergonomics, GSI proliferation, debugging difficulty

**Defend it:** "When would you deliberately choose multiple tables over single-table design, even knowing the join-avoidance benefits?" — have a real opinion here, not a textbook one.

---

## Phase 4 — Consistency, transactions, streams, capacity (3–4 days)

**Hands-on:**

- [ ] Toggle `ConsistentRead=True` in boto3 and identify when you'd actually need it
- [ ] Implement `transact_write_items` for a multi-item invariant (e.g., decrement inventory + write order atomically)
- [ ] Check whether Floci supports DynamoDB Streams; if not, still write the Terraform for enabling Streams
- [ ] Know the Lambda trigger pattern for Streams cold, even without testing it locally
- [ ] Deliberately model a hot-partition scenario (e.g., one high-traffic tenant key)
- [ ] Apply a write-sharding fix (suffix the partition key, fan out reads) and verify it in Floci

**Core concepts:**

- [ ] Eventually consistent vs. strongly consistent reads — cost and latency tradeoffs
- [ ] Why GSIs are always eventually consistent
- [ ] Transactions: 2x cost, 100-item/4MB limits, when they're worth it vs. idempotent single-item writes
- [ ] Streams → event-driven fan-out (CDC pattern)
- [ ] Hot partitions and write sharding

**Defend it:** "Your table has a hot partition under load. Diagnose it, then fix it two different ways with different tradeoffs."

---

## Phase 5 — Global tables, DAX, and system-design framing

**Hands-on (design-level — Floci can't fully simulate this phase):**

- [ ] Read the Global Tables replication model in depth
- [ ] Read the DAX caching model in depth
- [ ] Rewrite your existing geo-distributed feature flag architecture as a system-design doc: request flow, consistency guarantees, failure modes, cost model
- [ ] Extend that doc with what you'd change at 100x scale

**Core concepts:**

- [ ] Global Tables: multi-region active-active, last-writer-wins conflict resolution
- [ ] What last-writer-wins implies for upstream data model choices (e.g., avoid counters needing cross-region strong consistency)
- [ ] DAX: write-through cache, microsecond reads
- [ ] Where DAX doesn't help (write-heavy workloads, strongly consistent read requirements)
- [ ] When to reach for DynamoDB vs. Aurora/Postgres vs. pairing with a search index like OpenSearch

**Defend it:** "Redesign your feature flag system for 10x global scale. What breaks first, and what's your fix?" — this is the actual interview question shape to rehearse.

---
