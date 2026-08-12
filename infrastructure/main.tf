resource "aws_dynamodb_table" "music-dynamodb-table" {
  name         = "Music"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "Artist"
  range_key    = "SongTitle"
  attribute {
    name = "Artist"
    type = "S"
  }
  attribute {
    name = "SongTitle"
    type = "S"
  }
}