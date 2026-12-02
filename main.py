from io import StringIO
import os
import boto3
import pandas as pd
import requests

# API URL
url = "https://jsonplaceholder.typicode.com/posts"

# fetch data
response = requests.get(url)
response.raise_for_status()
data = response.json()

# convert to DataFrame
df = pd.DataFrame(data)

# convert to csv
csv_buffer = StringIO()
df.to_csv(csv_buffer, index=False)

# upload to s3
s3 = boto3.client(
    "s3",
    aws_access_key_id=os.environ["AWS_ACCESS_KEY_ID"],
    aws_secret_access_key=os.environ["AWS_SECRET_ACCESS_KEY"],
)

s3.put_object(
    Bucket="gowthami-git",
    Key="gitpractice.csv",
    Body=csv_buffer.getvalue(),
)
print("file successfully uploaded")
