# Week 1 • Day 2 — System Prompt & Temperature

## Objective

The goal of Day 2 is to learn how to guide an LLM's behavior using a **System Prompt** and understand how the **temperature** parameter affects the model's creativity.

Unlike Day 1, where the model simply answered a question, today we instruct the model to behave as a **Brand Manager** and generate a company name.

---

## Project Structure

```text
AI-ENGINEERING/
│
├── .env
│
└── week1/
    └── day2/
        ├── sys_temp.py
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

---

## Run the Project

```bash
uv run sys_temp.py
```

---

## What You'll Learn

- What a System Prompt is
- Difference between System and User messages
- How to control the AI's behavior
- What Temperature means
- How creativity changes with different temperature values

---

## Code Flow

```text
User Prompt
        │
        ▼
System Prompt
        │
        ▼
Groq Client
        │
        ▼
Llama 3.3 70B Versatile
        │
        ▼
Generated Response
        │
        ▼
Print Output
```

---

# Code Walkthrough

## 1. Load Environment Variables

```python
load_dotenv()
```

Loads the variables from the `.env` file.

---

## 2. Create the Groq Client

```python
client = Groq(api_key=groq_api_key)
```

Authenticates your application with the Groq API.

---

## 3. Select the Model

```python
model = "llama-3.3-70b-versatile"
```

Specifies the LLM that will generate the response.

---

## 4. Create the System Prompt

```python
message_system = {
    "role": "system",
    "content": "You are a brand manager who suggests name for my food company. Name should be in one word. Suggest only one name."
}
```

The **System Prompt** defines the AI's behavior.

Instead of behaving like a general-purpose assistant, the model now acts as a **Brand Manager**.

It also follows additional constraints:

- Suggest only one name
- Name should be one word

---

## 5. Create the User Prompt

```python
message = {
    "role": "user",
    "content": "Suggest a name for my food company."
}
```

The user asks the actual question.

---

## 6. Create the Conversation

```python
messages = [
    message_system,
    message
]
```

The Chat Completion API processes messages in order.

The model first reads the **System Prompt**, then the **User Prompt**.

---

## 7. Temperature

```python
temperature = 2
```

Temperature controls the randomness and creativity of the model.

| Temperature | Behavior |
|-------------|----------|
| 0.0 | Very deterministic and consistent |
| 0.2 | Mostly predictable |
| 0.7 | Balanced creativity |
| 1.0 | More creative |
| 2.0 | Highly creative and diverse responses |

In this example:

```python
temperature=2
```

The model is encouraged to generate highly creative brand names.

---

## 8. Send the Request

```python
response = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature=2
)
```

The request is sent to the model along with the system prompt and temperature setting.

---

## 9. Extract the Response

```python
answer = response.choices[0].message.content
```

Retrieves the generated company name.

---

# Example Conversation

### System

```
You are a brand manager.

Suggest only one one-word name for a food company.
```

### User

```
Suggest a name for my food company.
```

### Assistant

```
Savora
```

---

# Key Concepts

## System Prompt

Defines **who the AI should behave as**.

Examples:

- Teacher
- Software Engineer
- Doctor
- Brand Manager
- Travel Guide
- Recruiter

The System Prompt provides the model with instructions before it processes the user's request.

---

## User Prompt

Represents the actual request from the user.

Example:

```
Suggest a name for my food company.
```

---

## Temperature

Controls the randomness of the generated output.

Lower values produce more predictable responses.

Higher values produce more creative and diverse responses.

---

# Learning Outcome

By the end of Day 2, you should understand:

- The purpose of a System Prompt
- How System and User messages work together
- How to guide an LLM's behavior
- How the temperature parameter influences creativity
- How to build more controlled and consistent AI applications

---

# Next Step

**Week 1 • Day 3:** Learn about **Tokens & Tokenizing** and how LLMs calculates tokens.