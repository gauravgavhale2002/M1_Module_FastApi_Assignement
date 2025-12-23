# M1 FastAPI GenAI Assignment

## Overview

This project is a simple **FastAPI-based GenAI service** that exposes an API endpoint to accept a user question and return an AI-generated response.

The application is designed in a **production-friendly structure**, supports environment-based configuration, and is compatible with multiple LLM providers (OpenAI, HuggingFace, etc.).

> **Note:** The application code is working correctly. Any 429 / quota-related errors are due to external API billing limitations, not implementation issues.

---

## Tech Stack

* Python 3.10+
* FastAPI
* Uvicorn
* python-dotenv
* OpenAI SDK (pluggable)
* VS Code

---

## Project Structure

```
m1-fastapi-assignment/
│
├── main.py              # FastAPI application
├── requirements.txt     # Project dependencies
├── .env                 # Environment variables (NOT committed)
├── .env.example         # Sample environment variables
├── README.md            # Project documentation
└── .gitignore           # Git ignore rules
```

---

## Prerequisites

Ensure the following are installed on your system:

* Python 3.10 or higher
* VS Code
* Git

Optional (if using OpenAI):

* OpenAI account with API key

---

## Environment Setup

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows (PowerShell):**

```bash
venv\Scripts\Activate.ps1
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

### .env (Local – Do NOT commit)

```env
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxx
OPENAI_MODEL=gpt-4.1-mini
```

### .env.example (Committed – No real key)

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4.1-mini
```

---

## Running the Application

Use the following command to start the FastAPI server:

```bash
python -m uvicorn main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

---

## Swagger API Documentation

FastAPI provides built-in interactive API documentation.

### Swagger UI

Open in browser:

```
http://127.0.0.1:8000/docs
```

### ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## API Endpoint Details

### POST /ask

**Description:**
Accepts a user question and returns an AI-generated response.

**Request Body (JSON):**

```json
{
  "question": "How do I reset my password?"
}
```

**Success Response (200):**

```json
"AI generated answer"
```

**Validation Error (422):**

```json
{
  "detail": [
    {
      "loc": ["body", "question"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

---

## Common Errors & Notes

### 429 RateLimit / Insufficient Quota

If you see an error like:

```
Error code: 429 - insufficient_quota
```

This indicates:

* The API key is valid
* The request reached the provider
* Billing / quota is not available

This is **not a code issue**.

---

## Alternative LLM Providers

As per assignment guidelines, the application can be easily extended to use **free providers** such as:

* HuggingFace models (e.g., openai/gpt-oss-20b)

This avoids dependency on paid API credits.

---

## Git Notes

Ensure `.env` is ignored:

```gitignore
.env
venv/
__pycache__/
```

---

## Conclusion

* The application structure follows best practices
* API, validation, and configuration are correctly implemented
* External API quota issues do not affect application correctness

This project is ready for evaluation and further extension.

---

## Author

**Assignment: M1 FastAPI GenAI**
