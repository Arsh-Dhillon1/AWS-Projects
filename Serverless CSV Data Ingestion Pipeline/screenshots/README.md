# Serverless CSV Data Ingestion Pipeline

This project demonstrates a **serverless data ingestion pipeline on AWS** where CSV files uploaded to Amazon S3 automatically trigger an AWS Lambda function to process and store structured data into Amazon DynamoDB.

The architecture follows an **event-driven serverless pattern**, eliminating the need to manage servers while enabling scalable and automated data processing.

---

## Architecture

```
CSV Upload
    │
    ▼
Amazon S3 (uploads/)
    │
S3 Event Notification
    │
    ▼
AWS Lambda (Python)
    │
Parse CSV
    │
    ▼
Amazon DynamoDB
```

---

## Workflow

1. A CSV file is uploaded to the **S3 bucket** inside the `uploads/` directory.
2. An **S3 event notification** triggers the Lambda function.
3. Lambda downloads the CSV file to temporary storage (`/tmp`).
4. The CSV is parsed using Python's `csv.DictReader`.
5. Each row is validated and inserted into a **DynamoDB table**.
6. The processed records become immediately available for querying.

---

## Example CSV Input

```
item_id,item_name,item_price,category
101,Chocolate Shake,120,shake
102,Strawberry Shake,100,shake
103,Blueberry Shake,180,shake
```

---

## DynamoDB Table Structure

Table Name: `CafeMenu`

| Attribute | Type | Description |
|-----------|------|-------------|
| item_id | String (Partition Key) | Unique item identifier |
| item_name | String | Name of menu item |
| item_price | Number | Item price |
| category | String | Item category |

---

## AWS Services Used

- Amazon S3
- AWS Lambda
- Amazon DynamoDB
- Amazon CloudWatch

---

## Key Features

- Event-driven serverless architecture
- Automated CSV data ingestion
- Scalable processing with AWS Lambda
- Structured data storage in DynamoDB
- CloudWatch logging for monitoring and debugging

---

## Security Considerations

- S3 bucket policies grant least-privilege access to the Lambda execution role
- No public access to data storage
- IAM roles used for controlled service interactions

---

## Tech Stack

- **AWS:** S3, Lambda, DynamoDB, CloudWatch
- **Language:** Python (Boto3)
- **Architecture:** Serverless Event-Driven

---

## Future Improvements

- CSV schema validation
- Duplicate record detection
- Batch writes to DynamoDB for better performance
- Moving processed files to a `/processed/` folder
- API Gateway integration for data retrieval

---

## Author

Arsh Dhillon