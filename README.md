# Cloud File Storage System Using LocalStack

## Cloud Computing Internship – Task 2

### Project Overview

This project demonstrates local AWS service emulation using LocalStack. It provides a web-based application for uploading, storing, listing and downloading files using Amazon S3 and DynamoDB.

The entire application runs locally without requiring a real AWS account or incurring AWS service charges.

## Objectives

- Understand Amazon S3 object storage.
- Learn DynamoDB NoSQL database concepts.
- Use AWS SDK and CLI with a local endpoint.
- Automate cloud resource provisioning.
- Develop and test cloud applications locally.

## Technologies Used

- Python
- Flask
- Boto3 (AWS SDK for Python)
- Amazon S3
- Amazon DynamoDB
- LocalStack 3.8.1 Community Edition
- Docker
- Docker Compose
- HTML and CSS

## Features

- Web-based file upload interface.
- File storage in an emulated S3 bucket.
- Automatic metadata storage in DynamoDB.
- Display of filename, file size and upload date.
- File retrieval using generated S3 download links.
- Automatic S3 bucket and DynamoDB table provisioning.
- Application health monitoring.
- Local AWS service emulation.

## Project Architecture

User → Flask Web Application → Boto3 → LocalStack → S3 and DynamoDB

S3 stores uploaded files, while DynamoDB stores their corresponding metadata.

## Project Files

- app.py – Flask web application.
- setup.py – Automatic resource provisioning script.
- docker-compose.yml – LocalStack container configuration.
- requirements.txt – Python dependencies.
- .gitignore – Excludes local data and unnecessary files.
- README.md – Project documentation.

## Installation and Execution

### Step 1: Start LocalStack

`docker compose up -d`

### Step 2: Install Python dependencies

`python -m pip install -r requirements.txt`

### Step 3: Provision AWS resources

`python setup.py`

### Step 4: Run the application

`python app.py`

### Step 5: Open the application

http://localhost:5001

## AWS Resources

| Service | Resource Name |
|---|---|
| Amazon S3 | cloud-file-storage |
| DynamoDB | FileMetadata |
| LocalStack Endpoint | http://localhost:4566 |
| Flask Application | http://localhost:5001 |

## AWS CLI Verification

Verify the S3 bucket:

`docker exec localstack awslocal s3 ls`

Verify uploaded objects:

`docker exec localstack awslocal s3 ls s3://cloud-file-storage/`

Verify DynamoDB tables:

`docker exec localstack awslocal dynamodb list-tables`

Verify stored metadata:

`docker exec localstack awslocal dynamodb scan --table-name FileMetadata`

## Health Check

http://localhost:5001/health

Expected response: `{"status":"healthy"}`

## Testing Results

- LocalStack container startup – Passed
- Automatic S3 bucket creation – Passed
- Automatic DynamoDB table creation – Passed
- File upload – Passed
- Metadata storage and retrieval – Passed
- File download – Passed
- AWS CLI verification – Passed
- Application health check – Passed

## Cost and Security

This project uses LocalStack Community Edition for local AWS service emulation. No real AWS account or paid AWS resources are required.

Local application data and environment files are excluded from the GitHub repository using .gitignore.

## Conclusion

This project successfully demonstrates cloud storage, NoSQL metadata management, AWS SDK integration, Docker-based local emulation and automated resource provisioning without using paid AWS infrastructure.

## Developed By

Rupashree

Cloud Computing Internship – Task 2