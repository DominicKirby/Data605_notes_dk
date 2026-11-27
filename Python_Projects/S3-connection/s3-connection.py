import boto3
from pprint import pprint
import json
from IPython.display import display, HTML
import pandas as pd
from io import StringIO


s3_client = boto3.client('s3')

bucket_list = s3_client.list_buckets()

# pprint(bucket_list)

# list of ONLY bucket names

# for bucket in bucket_list['Buckets']:
#     print(bucket['Name'])


# Specific bucket
bucket_name = "data-eng-resources"

# Slices the objects in a bucket that we can specify
# Prefix is the prefix of the object e.g. data602
bucket_contents = s3_client.list_objects_v2(Bucket=bucket_name)

# pprint(bucket_contents)


# List of bucket object keys
names_list = []

for bucket_object in bucket_contents['Contents']:
    names_list.append(bucket_object['Key'])
pprint(names_list)


# pprint(bucket_contents, sort_dicts=False)


# Setting the output in pages not in one long file
# paginator = s3_client.get_paginator("list_objects_v2")
# # print(paginator)
#
# page_iterator = paginator.paginate(Bucket=bucket_name, PaginationConfig={'PageSize': 10})
# # print(page_iterator)
#
#
# # Each page would be its own item, in this case this is shortened to 10 per page
# page_no = 1
# for page in page_iterator:
#     print(f"---Page {page_no}---")
#     for object in page['Contents']:
#         print(object['Key'])
#     page_no += 1




s3_object = s3_client.get_object(Bucket=bucket_name, Key="python/chatbot-intent.json")

# b = bytes, provides a raw stream of bytes instead of a py dict
# Schema on read as we have to specify it
body = s3_object['Body'].read()

chatbot_intent = json.loads(body)

# pprint(chatbot_intent)


object_key = "python/happiness-2019.csv"

# Load this data into a usable form
s3_csv_object = s3_client.get_object(Bucket=bucket_name, Key= object_key)

csv_body = s3_csv_object['Body']

happiness = pd.read_csv(csv_body)

# print(happiness)
#

# object_key = 'python/fish-market.csv'
#
# s3_fish_market_csv = s3_client.get_object(Bucket=bucket_name, Key= object_key)
#
# fish_market_body = s3_fish_market_csv['Body']
#
# df = pd.read_csv(fish_market_body)
#
# df = df.groupby(["Species"]).mean()
#
# bucket_name = "data-eng-resources"
# file_name = 'Data605/fish/Dominic'
#
# csv_buffer = StringIO()
# df.to_csv(csv_buffer, index = False)
#
# s3_client.put_object(Bucket=bucket_name, Key=file_name, Body=csv_buffer.getvalue())



# ------------------- Lambda Function ---------------------------
#
# import json
# import urllib.parse
# import datetime
# import boto3
#
# s3 = boto3.client('s3')
#
#
# def lambda_handler(event, context):
#     print("Received events", json.dumps(event))
#
#     for record in event["Records"]:
#         # Get Bucket and Key name from the event records
#         bucket = record["s3"]["bucket"]["name"]
#         key = urllib.parse.unquote_plus(record["s3"]["object"]["key"])
#         print(f"Processing s3://{bucket}/{key}")
#
#         # Get Object content
#         response = s3.get_object(Bucket=bucket, Key=key)
#         text = response["Body"].read().decode("utf-8")
#
#         # Setting up a report to display information about the event
#         report = {
#             "source_file": key,
#             "word_count": len(text.split()),
#             "character_count": len(text),
#             "line_count": len(text.splitlines()),
#             "processed_at": datetime.datetime.now().isoformat()
#         }
#
#         # DO NOT WRITE BACK INTO THE SAME LOCATION
#         # Slicing the final item of the directory in the key and removing the suffix
#         filename = key.split("/")[-1].rsplit(".", 1)[0]
#         report_key = f"reports/dominic/{filename}.json"
#
#         # Adding to s3
#         s3.put_object(Bucket=bucket, Key=report_key, Body=json.dumps(report), ContentType="application/json")
#
#         print(f"Saved report to s3://{bucket}/{report_key}")
#
#     return {"statusCode": 200, "body": "Done"}

