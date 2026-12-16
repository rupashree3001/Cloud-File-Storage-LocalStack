import boto3

config = {
    "endpoint_url": "http://localhost:4566",
    "aws_access_key_id": "test",
    "aws_secret_access_key": "test",
    "region_name": "us-east-1"
}

# Connect to LocalStack
s3 = boto3.client("s3", **config)
dynamodb = boto3.client("dynamodb", **config)

# Create S3 bucket
bucket_name = "cloud-file-storage"

buckets = s3.list_buckets()["Buckets"]

if not any(b["Name"] == bucket_name for b in buckets):
    s3.create_bucket(Bucket=bucket_name)
    print("S3 bucket created successfully!")
else:
    print("S3 bucket already exists.")

# Create DynamoDB table
table_name = "FileMetadata"

if table_name not in dynamodb.list_tables()["TableNames"]:
    dynamodb.create_table(
        TableName=table_name,
        KeySchema=[
            {"AttributeName": "file_id", "KeyType": "HASH"}
        ],
        AttributeDefinitions=[
            {"AttributeName": "file_id", "AttributeType": "S"}
        ],
        BillingMode="PAY_PER_REQUEST"
    )

    dynamodb.get_waiter("table_exists").wait(
        TableName=table_name
    )

    print("DynamoDB table created successfully!")
else:
    print("DynamoDB table already exists.")

print("LocalStack setup completed!")