import boto3
import botocore.config
import json

from datetime import datetime

def blog_generate_using_bedrock(blogtopic:str)-> str:
    prompt=f"""<s>[INST]Human: Write a 200 words blog on the topic {blogtopic}
    Assistant:[/INST]
    """

    body={
        "prompt":prompt,
        "max_gen_len":512,
        "temperature":0.5,
        "top_p":0.9
    }

    try:
        bedrock=boto3.client("bedrock-runtime",
        region_name="us-east-1",
        config=botocore.config.Config(read_timeout=300,retries={'max_attempts':3}))
        #read_timeout=300 → Waits up to 300 seconds (5 minutes) for a response before timing out.
        #retries={'max_attempts': 3} → Automatically retries the request up to 3 times if it temporarily fails.

        response=bedrock.invoke_model(body=json.dumps(body),modelId="meta.llama2-13b-chat-v1")

        response_content=response.get('body').read()
        response_data=json.loads(response_content)
        print(response_data)
        blog_details=response_data['generation']
        return blog_details
    except Exception as e:
        print(f"Error generating the blog:{e}")
        return ""

#Saving blog in amazonS3 bucket. 
def save_blog_details_s3(s3_key,s3_bucket,generated_blog):
    s3=boto3.client('s3')

    try:
        s3.put_object(Bucket = s3_bucket, Key = s3_key, Body =generated_blog )
        print("Code saved to s3")

    except Exception as e:
        print("Error when saving the code to s3")


#lambda_handler() is the main function that AWS Lambda runs whenever it receives a request. It reads the blog topic from the API request, generates a blog using Amazon Bedrock, saves the generated blog as a text file in an Amazon S3 bucket, and finally returns a success message to the user.
def lambda_handler(event, context):
    # TODO implement
    event=json.loads(event['body'])
    blogtopic=event['blog_topic']

    generated_blog=blog_generate_using_bedrock(blogtopic=blogtopic)

    if generated_blog:
        current_time=datetime.now().strftime('%H%M%S')
        s3_key=f"blog-output/{current_time}.txt"
        s3_bucket='aws_bedrock'
        save_blog_details_s3(s3_key,s3_bucket,generated_blog)
    else:
        print("No blog was generated")

    return{
        'statusCode':200,
        'body':json.dumps('Blog Generation is completed')
    }

# User/Postman Frontend
#       │
#       ▼
# API Gateway #API Gateway is an AWS service that receives HTTP 
              #requests from users and forwards them to services like AWS Lambda.
#       │
#       ▼
# lambda_handler(event, context)
#       │
#       ▼
# blog_generate_using_bedrock(blogtopic)
#       │
#       ▼
# bedrock.invoke_model(...)   ← Request to Amazon Bedrock
#       │
#       ▼
# Bedrock returns generated blog
#       │
#       ▼
# Lambda saves it to S3
#       │
#       ▼
# Lambda returns success response