import boto3
import os
from botocore.exceptions import NoCredentialsError
from typing import BinaryIO

S3_BUCKET = os.getenv("S3_BUCKET", "printsmart-files")
S3_ACCESS_KEY = os.getenv("AWS_ACCESS_KEY_ID")
S3_SECRET_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
S3_REGION = os.getenv("AWS_REGION", "us-east-1")
S3_ENDPOINT = os.getenv("S3_ENDPOINT")  # For MinIO, set to http://minio:9000

s3_client = boto3.client(
    's3',
    aws_access_key_id=S3_ACCESS_KEY,
    aws_secret_access_key=S3_SECRET_KEY,
    region_name=S3_REGION,
    endpoint_url=S3_ENDPOINT
)

def upload_to_s3(file_obj: BinaryIO, file_key: str) -> str:
    try:
        s3_client.upload_fileobj(file_obj, S3_BUCKET, file_key)
        if S3_ENDPOINT:
            # MinIO case
            return f"{S3_ENDPOINT}/{S3_BUCKET}/{file_key}"
        else:
            # AWS S3 case
            return f"https://{S3_BUCKET}.s3.{S3_REGION}.amazonaws.com/{file_key}"
    except NoCredentialsError:
        raise Exception("S3 credentials not available")
    except Exception as e:
        raise Exception(f"Upload failed: {str(e)}")

def delete_from_s3(file_key: str):
    try:
        s3_client.delete_object(Bucket=S3_BUCKET, Key=file_key)
    except Exception as e:
        raise Exception(f"Delete failed: {str(e)}")