### Amazon S3

Amazon S3 - rent hard drives instead (buckets)

Data Lake storage with any file types
Designed to be completely secure

1 in 100 bn chance of losing data

Each file is an Object, has associated meta data, folders are a lie, you do not have a folder system to navigate, just items "in a folder" have that folder name as a prefix i.e. not /hello -> /world
but /hello/world as one string.

Namespace
- Global - names from anywhere cannot be the same
- Account regional - names only unique to ones you created 

Schema on read -> you have to specify the schema when you want to read from it


#### Amazon Lambda 
Serverless computing - AWS sorts the server usage automatically 

Run code on a website that automatically calls up the correct specification server

