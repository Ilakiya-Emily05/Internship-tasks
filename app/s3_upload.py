import boto3
import json

def upload_results(data, bucket_name, file_name):

    s3 = boto3.client("s3")

    json_data = json.dumps(data)

    s3.put_object(
        Bucket=bucket_name,
        Key=file_name,
        Body=json_data,
        ContentType="application/json"
    )