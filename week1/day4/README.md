# Week 1 • Day 4 — Structured JSON Output using Pydantic

## Objective

The goal of Day 4 is to learn how to make an LLM return **structured JSON** instead of free-form text.

In this project, we:

- Define a schema using **Pydantic**
- Convert the schema into JSON Schema
- Instruct the LLM to follow the schema
- Parse the JSON response
- Validate the response using Pydantic

This approach makes AI responses reliable and easy to integrate into real-world applications.

---

## Project Structure

```text
AI-ENGINEERING/
│
├── .env
│
└── week1/
    └── day4/
        ├── json_pydantic.py
        ├── README.md
        ├── pyproject.toml
        ├── requirements.txt
        └── uv.lock
```

> **Note:** The `.env` file is stored in the project root (`AI-ENGINEERING/`) and contains the `GROQ_API_KEY`.

---

## Prerequisites

- Python 3.10+
- uv
- Groq API Key
- Pydantic

---

## Run the Project

```bash
uv run json_pydantic.py
```

---

# What You'll Learn

- What structured output is
- Why JSON is preferred over plain text
- How Pydantic works
- What JSON Schema is
- How to validate AI responses
- How to parse JSON returned by an LLM

---

# Code Flow

```text
Raw User Text
      │
      ▼
System Prompt + JSON Schema
      │
      ▼
Groq LLM
      │
      ▼
JSON Response
      │
      ▼
json.loads()
      │
      ▼
Pydantic Validation
      │
      ▼
Python Object
```

---

# Code Walkthrough

## 1. Define the Schema

```python
class Ticket(BaseModel):
    name: str
    email: str
    address: str
```

This Pydantic model defines the expected structure of the response.

The LLM should return exactly these fields.

---

## 2. Generate the JSON Schema

```python
schema = Ticket.model_json_schema()
```

Pydantic automatically converts the model into a standard JSON Schema.

The schema is later provided to the LLM as part of the instructions.

---

## 3. Specify the Response Format

```python
response_format = {
    "type": "json_object"
}
```

This tells the model that the output must be a valid JSON object.

Instead of generating paragraphs, the model returns structured JSON.

---

## 4. Create the System Prompt

```python
system_prompt = f"""
Extract the personal information strictly based on this JSON schema:
{schema}
"""
```

The System Prompt instructs the LLM to follow the schema exactly.

This significantly improves consistency.

---

## 5. Create the User Prompt

```python
text = """
Hello, my name is Akhand...
"""

prompt = f"""
You are a customer support agent.

You have to extract the personal information from the given text:

{text}
"""
```

The user provides unstructured text containing multiple pieces of information.

---

## 6. Send the Request

```python
response = client.chat.completions.create(
    model=model,
    messages=messages,
    response_format=response_format
)
```

The model processes:

- System Prompt
- JSON Schema
- User Prompt

and generates a structured JSON response.

---

## 7. Parse the JSON

```python
raw_json = answer

data = json.loads(raw_json)
```

The JSON string is converted into a Python dictionary.

---

## 8. Validate with Pydantic

```python
ticket = Ticket(**data)
```

Pydantic validates:

- Required fields
- Data types
- Structure

If the JSON doesn't match the schema, Pydantic raises a validation error.

---

## 9. Access the Data

```python
print(ticket.name)

print(ticket.address)

print(ticket.email)
```

Since `ticket` is a Pydantic object, fields can be accessed using dot notation.

---

# Example Input

```text
Hello, my name is Akhand.

I have bought an iPhone 15 Pro Max.

My address is Delhi, India.

My email is abc@gmail.com.

My contact number is 9876543210.
```

---

# Example Output

```json
{
  "name": "Akhand",
  "email": "abc@gmail.com",
  "address": "Delhi, India"
}
```

---

# Why Use Structured Output?

Without structured output, the model might respond like:

```text
The customer's name is Akhand.

He lives in Delhi, India.

His email is abc@gmail.com.
```

Although readable, this format is difficult for applications to process automatically.

Structured JSON makes integration straightforward.

---

# Why Use Pydantic?

Pydantic provides:

- Data validation
- Type checking
- Automatic JSON Schema generation
- Easy conversion between JSON and Python objects

Example:

```python
ticket.name
ticket.email
ticket.address
```

instead of manually extracting values from dictionaries.

---

# Key Concepts

## Structured Output

A response generated in a predefined format instead of natural language.

---

## JSON Schema

A specification that describes the expected structure of a JSON object.

---

## Pydantic

A Python library used for data validation and parsing based on type hints.

---

## Validation

Ensures the generated response conforms to the expected schema before your application uses it.

---

# Learning Outcome

By the end of Day 4, you should understand:

- How to generate structured JSON using an LLM
- How to define schemas with Pydantic
- How JSON Schema guides model output
- How to parse JSON into Python objects
- How to validate AI-generated data before using it in your application

---

# Next Step

**Week 1 • Day 5:** Create a mini project: **Resume Parser** which will extract the skills from pdf or doc file and return ATS score of a resume.