import boto3
import json
from botocore.exceptions import ClientError

def upload_results(data: dict, bucket_name: str, key: str, aws_access_key: str = None, aws_secret_key: str = None, region: str = "us-east-1"):
    """
    Uploads a JSON result to AWS S3.
    """
    try:
        if aws_access_key and aws_secret_key:
            s3 = boto3.client(
                "s3",
                aws_access_key_id=aws_access_key,
                aws_secret_access_key=aws_secret_key,
                region_name=region
            )
        else:
            s3 = boto3.client("s3")  

        s3.put_object(Bucket=bucket_name, Key=key, Body=json.dumps(data))
        print(f"Uploaded results to s3://{bucket_name}/{key}")
    except ClientError as e:
        print(f"Failed to upload to S3: {e}")
        raise