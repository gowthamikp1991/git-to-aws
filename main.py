import requests
import pandas as pd
import boto3
import os
from io import stringIO
#API URL
url="https://jsonplaceholder.typicode.com/posts"

#fetch data
response=requests.get(url)
data=response.json()

#convert to DataFrame
df=pd.DataFrame(data)

#convert to csv
csv_buffer=stringIO()
df.to_csv(csv_buffer,index=false)

#upload to s3
s3=boto3.client(
     's3',

        aws_access_key_id=os.environ["AWS_ACCESS_KEY_ID"],

       aws_access_key_id=os.environ["AWS_ACCESS_KEY_ID"],
       aws_secret_access_key=os.environ["AWS_SECRET_ACCESS_KEY"]
)

s3.put_object(
     Bucket='gowthamis3',
      key='data_customer.csv',
      Body=csv_buffer.getvalue()
)
print("file successfuly uploaded")
    
