import boto3
import json
import botocore.config
from datetime import datetime


def blog_generate_using_bedrock(blog_topic: str) -> str:
    prompt = f"""<s>[INST]Human: Write a 200 words blog on the topic {blog_topic}
    Assistant:[/INST]
    """

    body = {
        "prompt": prompt,
        "max_gen_len": 512,
        "temperature": 0.7,
        "top_p": 0.9
    }

    try:
        bedrock = boto3.client("bedrock-runtime", region_name="us-east-1",
                               config=botocore.config.Config(read_timeout=300, retries={'max_attempts': 3}))
        response = bedrock.invoke_model(body=json.dumps(body), modelId='us.meta.llama4-maverick-17b-instruct-v1:0')

        response_content = response.get('body').read()
        response_data = json.loads(response_content)
        print(f"Full Response: {response_data}")
        blog_details = response_data['generation']
        return blog_details

    except Exception as e:
        print(f"Error Generating the blog: {e}")
        return ""


def save_blog_details_s3(s3_key, s3_bucket, generate_blog):
    s3 = boto3.client('s3')
    try:
        s3.put_object(Bucket=s3_bucket, Key=s3_key, Body=generate_blog)
        print("Blog Saved to S3")
    except Exception as e:
        print(f"Error When saving the blog to S3: {e}")


def lambda_handler(event, context):
    event = json.loads(event['body'])
    blogtopic = event['blog_topic']

    generate_blog = blog_generate_using_bedrock(blog_topic=blogtopic)

    if generate_blog:
        current_time = datetime.now().strftime('%H_%M_%S')
        s3_key = f"Blog-output/{current_time}.txt"
        s3_bucket = 'aws-lambda-bedrock-v9'
        save_blog_details_s3(s3_key, s3_bucket, generate_blog)
    else:
        print("No Blog Was Generated")
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps("Blog Generation Failed")
        }

    return {
        'statusCode': 200,
        'headers': {'Content-Type': 'application/json'},
        'body': json.dumps("Blog Generation is Completed")
    }