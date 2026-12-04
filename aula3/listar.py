import boto3

s3 = boto3.client("s3")
resp = s3.list_objects_v2(Bucket="secretaria-sc-dados")
for obj in resp.get("Contents", []):
    print(obj["Key"], obj["Size"], "bytes")
