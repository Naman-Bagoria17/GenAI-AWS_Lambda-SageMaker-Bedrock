# AWS Lambda & Amazon SageMaker with Generative AI

[![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![AWS Services](https://img.shields.io/badge/AWS-Lambda%20%7C%20SageMaker%20%7C%20Bedrock%20%7C%20S3-orange?logo=amazon-aws&logoColor=white)](https://aws.amazon.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An end-to-end demonstration of building, deploying, and invoking Generative AI models using serverless architectures and managed machine learning endpoints on AWS. This repository features hands-on implementations for both **AWS Lambda** (integrating with Amazon Bedrock) and **Amazon SageMaker** (hosting open-source LLMs and Transformers).

---

## 📖 Table of Contents
1. [Project Overview](#-project-overview)
2. [Core Concepts](#-core-concepts)
3. [Key Features](#-key-features)
4. [Project Structure](#-project-structure)
5. [Component Breakdown](#-component-breakdown)
6. [Lambda vs. SageMaker Comparison](#-lambda-vs-sagemaker-comparison)
7. [Implementation Workflows](#-implementation-workflows)
   - [AWS Lambda / Bedrock Workflow](#1-aws-lambda--amazon-bedrock-serverless-workflow)
   - [Amazon SageMaker Endpoint Workflow](#2-amazon-sagemaker-model-deployment-workflow)
8. [Technologies Used](#-technologies-used)
9. [Installation & Setup](#-installation--setup)
10. [Configuration](#%EF%B8%8F-configuration)
11. [How to Run](#-how-to-run)
12. [Example Usage](#-example-usage)
13. [Future Improvements](#-future-improvements)
14. [Contributing](#-contributing)
15. [License](#-license)

---

## 🔍 Project Overview

This repository provides clear, deployable examples of cloud-based Generative AI workflows:
1. **Serverless AI Inference**: Invoking pre-trained LLMs on-demand using AWS Lambda and Amazon Bedrock, storing outputs in Amazon S3.
2. **Custom Model Hosting**: Deploying custom or open-source NLP and Large Language Models (LLMs) to dedicated, real-time Amazon SageMaker Endpoints.

It serves as a developer's blueprint for deciding between lightweight API-driven AI integration and full control over hosted model infrastructure.

---

## 🧠 Core Concepts

### What is AWS Lambda?
AWS Lambda is a serverless, event-driven compute service that runs your application code in response to events (e.g., API requests via API Gateway or file uploads to S3) without provisioning or managing servers. It scales automatically, runs only when called, and bills you down to the millisecond of runtime.

### What is Amazon SageMaker?
Amazon SageMaker is a fully managed machine learning service. It provides developers and data scientists with the tools and infrastructure to build, train, and deploy machine learning models at scale, abstracting away underlying server configurations.

### Serverless AI Inference vs. SageMaker Inference
*   **Serverless AI Inference (Bedrock/Lambda)**: Runs without persistent compute. You send a request, a Lambda function executes, calls a model API (such as Bedrock), processes the response, and shuts down. You pay only per request and execution time, offering maximum simplicity and cost efficiency for API-based workflows.
*   **SageMaker Deployment & Inference**: Runs your chosen model inside a dedicated, persistent Docker container hosted on virtual servers (instances). You can deploy custom weights (e.g. Hugging Face Transformers) and configure GPUs, parameters, and model-sharding. This provides complete control over model runtimes, low-latency, and high-throughput scaling.

---

## ✨ Key Features

*   **Serverless Blog Generator**: On-demand text generation using AWS Lambda to call Bedrock's Llama 2 model.
*   **Automated Storage**: Generated outputs are automatically written with precise timestamps to an Amazon S3 bucket.
*   **Pre-built DLC Deployment**: Deploying Hugging Face models using optimized deep learning containers (DLC) on SageMaker.
*   **TGI-Powered Multi-GPU Serving**: Sharding and hosting large models (`Falcon-40B-Instruct`) on `ml.g5.12xlarge` GPU instances with Hugging Face Text Generation Inference (TGI).
*   **Prompt Engineering Lab**: Step-by-step notebook guides covering unstructured prompts, structured RAG context, and one-shot/few-shot learning.
*   **Resource Cleanup**: Programmatic examples for deleting SageMaker endpoints and models to prevent cost overruns.

---

## 📂 Project Structure

```bash
Generative-AI-With-Cloud-main/
├── .gitignore
├── LICENSE
├── requirements.txt
├── theory.txt
├── AWS Lambda/
│   ├── app.py
│   └── Plan.png
└── AWS sagemaker/
    ├── sagemaker.ipynb
    └── Sagemaker2.ipynb
```

---

## 🛠️ Component Breakdown

| Path | Purpose & Context |
| :--- | :--- |
| **`AWS Lambda/app.py`** | A Python script containing the `lambda_handler` that parses input requests, invokes the Llama 2 model via Bedrock, and saves the text output to Amazon S3. |
| **`AWS Lambda/Plan.png`** | The architecture and data flow diagram depicting the AWS Lambda serverless execution chain. |
| **`AWS sagemaker/sagemaker.ipynb`** | A Jupyter notebook demonstrating how to deploy a Hugging Face QA model (`distilbert-base-uncased-distilled-squad`) to a standard SageMaker endpoint (`ml.m5.xlarge`). |
| **`AWS sagemaker/Sagemaker2.ipynb`** | An advanced notebook deploying the `Falcon-40B-Instruct` LLM using TGI on a multi-GPU `ml.g5.12xlarge` instance, with prompt engineering examples. |
| **`requirements.txt`** | Lists the required third-party Python dependencies (`boto3` and `sagemaker`) for local development. |
| **`theory.txt`** | A reference text file containing explanations of AWS Lambda, S3, SageMaker, and their differences. |

---

## ⚖️ Lambda vs. SageMaker Comparison

| Feature | AWS Lambda (with Bedrock) | Amazon SageMaker Endpoint |
| :--- | :--- | :--- |
| **Compute Model** | Serverless / Event-Driven | Managed Persistent Instances |
| **Primary Use Case** | API glue, lightweight tasks, Bedrock API wrappers | Hosting custom models, deep learning, GPU workloads |
| **Infrastructure** | Fully managed, ephemeral (no servers) | Dedicated virtual machines (CPUs/GPUs) |
| **Billing** | Per-request + execution duration (ms) | Hourly rate per active instance uptime |
| **Model Customization**| Limited to Bedrock models / fine-tunes | Unlimited (deploy any custom or public weights) |
| **Execution Limit** | Maximum 15 minutes timeout | No limit (always-on endpoint) |

---

## 🔄 Implementation Workflows

### 1. AWS Lambda & Amazon Bedrock Serverless Workflow

This workflow represents an event-driven generation process. The client calls API Gateway, triggering a Lambda execution which interacts with Bedrock and S3:

![AWS Lambda Blog Generation Workflow](AWS%20Lambda/Plan.png)

1.  **User Request**: A frontend client or testing tool (like Postman) sends an HTTP POST request to Amazon API Gateway containing the payload: `{"blog_topic": "<topic>"}`.
2.  **AWS Lambda Execution**: API Gateway routes the event, triggering the `lambda_handler()` function in `app.py`.
3.  **LLM Invocation**: The Lambda function initializes a `boto3` Bedrock Runtime client and sends a request invoking the Llama 2 model (`meta.llama2-13b-chat-v1`).
4.  **Response Generation & S3 Storage**: The generated response is parsed. The Lambda function writes the blog content, generates a unique timestamp key (e.g., `blog-output/123456.txt`), and uploads it to an Amazon S3 bucket (`aws_bedrock`).
5.  **Success Response**: The function returns a `200 OK` JSON response indicating completion.

### 2. Amazon SageMaker Model Deployment Workflow

This workflow represents the lifecycle of a dedicated model endpoint:

```mermaid
graph TD
    A[Notebook Session Init] --> B[Retrieve Hugging Face DLC Image URI]
    B --> C[Configure HuggingFaceModel Object]
    C --> D[Deploy Endpoint using model.deploy]
    D --> E[Client Sends Inference Input JSON]
    E --> F[Endpoint Returns JSON Predictions]
    F --> G[Teardown: delete_endpoint & delete_model]
```

1.  **Load Model & Config**: The Jupyter notebook initiates a SageMaker session, fetches the appropriate pre-built Deep Learning Container (DLC) Image URI, and creates a `HuggingFaceModel` representation with the desired Hugging Face Model ID.
2.  **Deploy Endpoint**: The model is deployed via `huggingface_model.deploy()`, spinning up the selected EC2 instance type (e.g. `ml.m5.xlarge` or `ml.g5.12xlarge`) loaded with the container.
3.  **Send Inference Request**: The client sends input payloads containing prompts or context dictionaries (such as `"inputs": {"question": "...", "context": "..."}`) using `predictor.predict()`.
4.  **Receive Predictions**: The SageMaker endpoint executes inference in real-time and returns the predicted outputs to the client.
5.  **Teardown**: The endpoint and model are deleted programmatically to stop ongoing charges.

---

## 💻 Technologies Used

*   **Python**: Core application and notebook scripting language.
*   **AWS Lambda**: Serverless execution environment.
*   **Amazon SageMaker**: Managed platform for deploying custom models.
*   **Amazon Bedrock**: API platform hosting foundation LLMs.
*   **Amazon S3 (Simple Storage Service)**: Secure cloud storage for generated assets.
*   **Boto3 & Botocore**: AWS SDK for Python.
*   **Hugging Face Hub & DLCs**: Source of models and pre-built Deep Learning Containers.
*   **Text Generation Inference (TGI)**: Optimization backend for large language models.

---

## 🚀 Installation & Setup

### Prerequisites
*   Python 3.8 or higher.
*   An active AWS Account.
*   AWS CLI installed on your local machine.

### Setup Instructions
1.  **Clone the Repository**:
    ```bash
    git clone <repository-url>
    cd Generative-AI-With-Cloud-main
    ```

2.  **Create a Virtual Environment**:
    *   **Windows**:
        ```bash
        python -m venv venv
        venv\Scripts\activate
        ```
    *   **macOS / Linux**:
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

---

## ⚙️ Configuration

Before running any scripts, configure your AWS CLI credentials:

```bash
aws configure
```

Provide the following details when prompted:
*   `AWS Access Key ID`
*   `AWS Secret Access Key`
*   `Default region name` (e.g., `us-east-1`)
*   `Default output format` (e.g., `json`)

> [!IMPORTANT]
> Make sure your AWS Identity and Access Management (IAM) user or role has sufficient permissions for `sagemaker:*`, `bedrock:*`, `s3:PutObject`, and `iam:GetRole`.

---

## 🕹️ How to Run

### Running the AWS Lambda Code
1.  Create an S3 bucket named `aws_bedrock` in your AWS Console (or modify the `s3_bucket` variable in `app.py` to match an existing bucket you own).
2.  Open the AWS Lambda console and create a new function using the **Python 3.10** (or higher) runtime.
3.  Ensure the IAM execution role associated with your Lambda function has policy permissions to:
    *   Invoke Bedrock models (`bedrock:InvokeModel`).
    *   Put objects into your S3 bucket (`s3:PutObject`).
4.  Copy the code from `AWS Lambda/app.py` into the Lambda code editor.
5.  Configure an API Gateway trigger (HTTP or REST API) and point it to the Lambda function.
6.  Test the Lambda function by configuring a test event with the following JSON format:
    ```json
    {
      "body": "{\"blog_topic\": \"Cloud Computing Trends in 2026\"}"
    }
    ```

### Running SageMaker Notebooks
1.  Launch **Amazon SageMaker Studio** or open a **SageMaker Notebook Instance**.
2.  Upload the `AWS sagemaker/` directory containing the `.ipynb` files.
3.  Select the **Python 3 (Data Science)** kernel.
4.  Open `sagemaker.ipynb` or `Sagemaker2.ipynb` and run the cells sequentially to deploy, predict, and clean up resources.

---

## 📝 Example Usage

### 1. AWS Lambda / Bedrock Example
**Client JSON Payload**:
```json
{
  "blog_topic": "Why Serverless is the Future of Development"
}
```

**S3 Log Output File (`blog-output/093012.txt`)**:
```text
Serverless computing represents a paradigm shift in how we build applications. By removing the need to manage infrastructure, developers can focus purely on code... [200 words]
```

### 2. SageMaker distilbert QA Example
**Input (in Python)**:
```python
data = {
    "inputs": {
        "question": "What is used for inference?",
        "context": "My Name is Philipp and I live in Nuremberg. This model is used with sagemaker for inference."
    }
}
response = predictor.predict(data)
print(response)
```

**Output**:
```json
{"score": 0.9987, "start": 68, "end": 77, "answer": "sagemaker"}
```

---

## 🔮 Future Improvements

*   **IaC Deployment**: Add a Terraform configuration or AWS CloudFormation template to deploy the Lambda function, S3 bucket, and API Gateway automatically.
*   **Dynamic UI**: Create a Streamlit frontend app that consumes the API Gateway URL for a clean user interface.
*   **SageMaker Auto-scaling**: Implement scaling policies to scale SageMaker endpoint instances down to 0 or 1 when idle to optimize costs.
*   **Bedrock Agent Integration**: Update the Lambda code to handle multi-turn conversations using Bedrock Agents.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to open issues or submit pull requests.

1. Fork the Repository.
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`).
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the Branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
