import boto3
import csv
import os

# AWS clients
s3 = boto3.client("s3")
dynamodb = boto3.resource("dynamodb")

# DynamoDB table name
TABLE_NAME = "CafeMenu"
table = dynamodb.Table(TABLE_NAME)


def lambda_handler(event, context):
    """
    Lambda function triggered by S3 when a CSV file is uploaded.
    It reads the CSV file, parses the rows, and stores them in DynamoDB.
    """

    # Extract bucket and object key from event
    record = event["Records"][0]
    bucket_name = record["s3"]["bucket"]["name"]
    object_key = record["s3"]["object"]["key"]

    print(f"Processing file: {object_key} from bucket: {bucket_name}")

    # Download file to Lambda temporary storage
    download_path = "/tmp/input.csv"
    s3.download_file(bucket_name, object_key, download_path)

    records_inserted = 0

    # Read CSV file
    with open(download_path, newline="") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:

            # Basic validation
            if not row.get("item_id"):
                print("Skipping invalid row:", row)
                continue

            # Convert price to number if present
            if "item_price" in row:
                try:
                    row["item_price"] = int(row["item_price"])
                except ValueError:
                    print("Invalid price value:", row["item_price"])

            # Insert record into DynamoDB
            table.put_item(Item=row)
            records_inserted += 1

    print(f"Inserted {records_inserted} records into DynamoDB")

    return {
        "statusCode": 200,
        "body": f"{records_inserted} records processed successfully"
    }