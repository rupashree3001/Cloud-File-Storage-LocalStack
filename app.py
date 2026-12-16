from flask import Flask, request, render_template_string, redirect
import boto3
from botocore.config import Config
from datetime import datetime
import uuid

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

config = {
    "endpoint_url": "http://localhost:4566",
    "aws_access_key_id": "test",
    "aws_secret_access_key": "test",
    "region_name": "us-east-1"
}

s3 = boto3.client(
    "s3",
    config=Config(
        s3={"addressing_style": "path"},
        signature_version="s3v4",
        request_checksum_calculation="when_required",
        response_checksum_validation="when_required"
    ),
    **config
)

dynamodb = boto3.resource("dynamodb", **config)

BUCKET = "cloud-file-storage"
table = dynamodb.Table("FileMetadata")

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Cloud File Storage</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #eef4ff;
            padding: 40px;
        }
        .container {
            max-width: 1000px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 15px;
        }
        h1 {
            color: #174ea6;
            text-align: center;
        }
        form {
            background: #f1f5f9;
            padding: 25px;
            text-align: center;
            border-radius: 10px;
        }
        button {
            background: #2563eb;
            color: white;
            border: none;
            padding: 12px 20px;
            border-radius: 6px;
            cursor: pointer;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }
        th, td {
            padding: 12px;
            border: 1px solid #ddd;
            text-align: center;
        }
        th {
            background: #2563eb;
            color: white;
        }
        a {
            color: #2563eb;
        }
        .footer {
            text-align: center;
            color: #64748b;
            margin-top: 30px;
        }
    </style>
</head>
<body>
<div class="container">

    <h1>Cloud File Storage System</h1>

    <p style="text-align:center;">
        Local AWS Service Emulation using LocalStack
    </p>

    <form action="/upload" method="POST"
          enctype="multipart/form-data">

        <input type="file" name="file" required>
        <button type="submit">Upload File</button>

    </form>

    <h2>Uploaded Files</h2>

    <table>
        <tr>
            <th>Filename</th>
            <th>Size (Bytes)</th>
            <th>Upload Date (UTC)</th>
            <th>Action</th>
        </tr>

        {% for file in files %}
        <tr>
            <td>{{ file.filename }}</td>
            <td>{{ file.size }}</td>
            <td>{{ file.upload_date }}</td>
            <td>
                <a href="/download/{{ file.file_id }}">
                    Download
                </a>
            </td>
        </tr>
        {% else %}
        <tr>
            <td colspan="4">No files uploaded yet.</td>
        </tr>
        {% endfor %}

    </table>

    <p class="footer">
        Powered by Flask, Amazon S3, DynamoDB and LocalStack
        <br>
        Local Emulation - No Real AWS Charges
    </p>

</div>
</body>
</html>
"""


@app.route("/")
def home():
    response = table.scan()
    files = response.get("Items", [])

    while "LastEvaluatedKey" in response:
        response = table.scan(
            ExclusiveStartKey=response["LastEvaluatedKey"]
        )
        files.extend(response.get("Items", []))

    return render_template_string(HTML, files=files)


@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")

    if not file or file.filename == "":
        return "Please select a file.", 400

    file_id = str(uuid.uuid4())
    filename = file.filename

    data = file.read()
    size = len(data)

    # Store file in S3
    s3.put_object(
        Bucket=BUCKET,
        Key=file_id,
        Body=data
    )

    # Store metadata in DynamoDB
    table.put_item(
        Item={
            "file_id": file_id,
            "filename": filename,
            "size": size,
            "upload_date": datetime.now(
                __import__("datetime").timezone.utc
            ).strftime("%Y-%m-%d %H:%M:%S")
        }
    )

    return redirect("/")


@app.route("/download/<file_id>")
def download(file_id):
    response = table.get_item(
        Key={"file_id": file_id}
    )

    if "Item" not in response:
        return "File not found", 404

    url = s3.generate_presigned_url(
        "get_object",
        Params={
            "Bucket": BUCKET,
            "Key": file_id,
            "ResponseContentDisposition": "attachment"
        },
        ExpiresIn=3600
    )

    return redirect(url)


@app.route("/health")
def health():
    return {"status": "healthy"}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001)