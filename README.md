# Snowbot: Your Snowflake Documentation AI Agent 🤖

## Overview

Welcome to **Snowbot**! This project is a demonstration for a panel interview for the Technical Instructor position at Snowflake. It showcases the development of an AI-powered agent using **AWS Bedrock**. The agent, "Snowbot," is designed to answer user questions by performing targeted searches within the Snowflake documentation.

This repository contains all the necessary files for a presentation that includes a theoretical lesson on AI agent development, followed by a practical demonstration of Snowbot.

***

## Features

* **Natural Language Queries**: Ask Snowbot questions about Snowflake in plain English.
* **Intelligent Search**: Snowbot searches the Snowflake documentation to find the most relevant answers.
* **AWS Bedrock Integration**: Built on the power of AWS Bedrock for cutting-edge AI capabilities.
* **Serverless Architecture**: Utilizes AWS Lambda for a scalable and cost-effective backend.

***

## How It Works

Snowbot operates through a simple yet powerful workflow:

1.  **User Interaction**: The user poses a question through a simple web interface.
2.  **AWS Lambda Trigger**: The user's query triggers the AWS Lambda function.
3.  **AWS Bedrock Agent**: The Lambda function invokes the AWS Bedrock agent, which is equipped with a knowledge base of Snowflake's documentation.
4.  **Answer Generation**: The agent processes the query, searches the documentation, and generates a comprehensive answer.
5.  **Response to User**: The final answer is returned to the user through the web interface.

***

## File Descriptions

Here's a breakdown of the key files in this repository:

* `lambda_function/`: This directory contains the AWS Lambda function that serves as the backend for our agent.
* `agent_instructions.txt`: A text file containing the specific instructions and prompts that guide the AI agent's behavior.
* `app.py`: A Python script for a simple web application (e.g., using Streamlit or Flask) that provides a user interface for interacting with Snowbot.
* `invoke_agent.py`: A utility script for directly invoking and testing the AWS Bedrock agent.
* `tool_api_schema.json`: This JSON file defines the API schema for any custom tools the agent might use.

***

## Resources Used

* **Python**: The primary programming language for the application.
* **AWS Bedrock**: The core AI service for building and deploying the agent.
* **AWS Lambda**: For running the serverless backend.
* **Snowflake Docs**: The documentation source and the subject of our AI agent's expertise.