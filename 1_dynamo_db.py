import boto3


dynamodb = boto3.resource(
    "dynamodb",
    endpoint_url="http://localhost:4566",
    aws_access_key_id="mock_access_key",
    aws_secret_access_key="mock_secret_key",
    region_name="us-east-1",
)

table = dynamodb.Table("Music")


def insert_data():
    table.put_item(Item={"Artist": "Dua Lipa", "SongTitle": "Physical"})
    print("Inserted successfully")


def read_data():
    response = table.get_item(Key={"Artist": "Dua Lipa", "SongTitle": "Physical"})
    item = response["Item"]
    print(item)


def delete_data():
    pass


def bulk_read():
    pass


def bulk_write():
    pass


def query_data():
    pass


def scan_table():
    pass


def update_data():
    pass


# TODO: sparse index

# TODO: wokring with indexes


# TODO: working with vector indexes

# TODO: Working with transactions


# TODO: TTL

if __name__ == "__main__":
    read_data()
