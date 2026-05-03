# 📝 AI Blog Generator — AWS Lambda + Amazon Bedrock

An AWS Lambda-powered serverless application that generates 200-word blogs on any topic using **Meta Llama 4 Maverick** via **Amazon Bedrock**, triggered through an **API Gateway** endpoint and saves the output to **Amazon S3**.

---

## 🏗️ Architecture

```
Client (Postman / Frontend)
        │
        ▼
  API Gateway (POST)
        │
        ▼
  AWS Lambda (Python)
        │
        ├──► Amazon Bedrock (Llama 4 Maverick) — generates blog
        │
        └──► Amazon S3 — saves generated blog as .txt
```

---

## 🚀 Features

- Generate blogs on any topic using Meta Llama 4 Maverick
- Serverless architecture — no servers to manage
- Automatically saves generated blogs to S3 with a timestamp-based filename
- Returns proper HTTP status codes (`200` on success, `500` on failure)

---

## 🛠️ Tech Stack

| Service | Purpose |
|---|---|
| AWS Lambda | Serverless compute |
| Amazon Bedrock | LLM inference (Llama 4 Maverick) |
| Amazon S3 | Blog storage |
| API Gateway | HTTP endpoint |
| Python 3.x | Runtime |
| boto3 | AWS SDK |

---

## 📦 Setup & Deployment

### 1. Clone the repository
```bash
git clone https://github.com/your-username/ai-blog-generator.git
cd ai-blog-generator
```

### 2. Install dependencies
```bash
pip install boto3 -t ./package
```

### 3. Configure IAM Permissions

Attach the following permissions to your Lambda execution role:

```json
{
  "Effect": "Allow",
  "Action": [
    "bedrock:InvokeModel",
    "s3:PutObject"
  ],
  "Resource": [
    "arn:aws:bedrock:us-east-1::foundation-model/us.meta.llama4-maverick-17b-instruct-v1:0",
    "arn:aws:s3:::aws-lambda-bedrock-v9/*"
  ]
}
```

### 4. Deploy to Lambda
- Zip the project and upload to AWS Lambda
- Set runtime to **Python 3.x**
- Set handler to `app.lambda_handler`
- Set timeout to at least **60 seconds**

### 5. Set up API Gateway
- Create a **POST** method
- Link it to your Lambda function
- Deploy to a stage (e.g., `dev`)

---

## 📬 API Usage

**Endpoint:**
```
POST https://<api-id>.execute-api.us-east-1.amazonaws.com/dev/blog-generation
```

**Request Body:**
```json
{
  "blog_topic": "Machine Learning and Generative AI"
}
```

**Success Response (`200`):**
```json
"Blog Generation is Completed"
```

**Failure Response (`500`):**
```json
"Blog Generation Failed"
```

---

## 🗂️ Project Structure

```
├── app.py               # Main Lambda handler
├── requirements.txt     # Python dependencies
└── README.md
```

---

## ⚠️ Important Notes

- Make sure **Llama 4 Maverick** model access is enabled in your AWS Bedrock console
- S3 bucket name must use hyphens, not underscores
- Lambda memory of **128 MB** is sufficient; timeout should be at least **60s**

---

## 📄 License

MIT License