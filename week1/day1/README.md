# Day 1 - First LLM Call

## Objective

The goal of Day 1 is to make the first API call to a Large Language Model (LLM) using the **Groq Python SDK**.

This project sends a prompt to the **Llama 3.3 70B Versatile** model and prints the generated response.

---

## Project Structure

```text
AI-ENGINEERING/
│
├── .env
│
└── week1/
    └── day1/
        ├── .venv/
        ├── .gitignore
        ├── .python-version
        ├── hello_llm.py
        ├── main.py
        ├── pyproject.toml
        ├── README.md
        ├── requirements.txt
        └── uv.lock
```

> **Note:** The `.env` file is located in the project root (`AI-ENGINEERING/`) and contains the `GROQ_API_KEY`.

---

## Prerequisites

- Python 3.10+
- `uv`
- A Groq API Key

---

## Environment Variables

Create a `.env` file in the root directory (`AI-ENGINEERING/`).

```env
GROQ_API_KEY=your_api_key_here
```

---

## Install Dependencies

If this is the first time setting up the project:

```bash
uv sync
```

or

```bash
uv pip install -r requirements.txt
```

---

## Run the Project

Navigate to the `day1` directory and execute:

```bash
uv run hello_llm.py
```

---

## Code Flow

```text
User Prompt
      │
      ▼
Create Message
      │
      ▼
Groq Client
      │
      ▼
Llama 3.3 70B Versatile
      │
      ▼
Generate Response
      │
      ▼
Print Output
```

---

## What the Code Does

### 1. Load Environment Variables

```python
load_dotenv()
```

Loads variables from the `.env` file.

---

### 2. Read the API Key

```python
groq_api_key = os.getenv("GROQ_API_KEY")
```

Retrieves the Groq API key.

---

### 3. Create the Client

```python
client = Groq(api_key=groq_api_key)
```

Authenticates your application.

---

### 4. Select the Model

```python
model = "llama-3.3-70b-versatile"
```

Specifies which LLM will answer the prompt.

---

### 5. Create the Message

```python
message = {
    "role": "user",
    "content": "Do you know MS Dhoni?"
}

messages = [message]
```

The message list represents the conversation sent to the model.

---

### 6. Send the Request

```python
response = client.chat.completions.create(
    model=model,
    messages=messages
)
```

The request is sent to the Groq API.

---

### 7. Extract the Response

```python
answer = response.choices[0].message.content
```

The generated text is extracted from the API response.

---

## Sample Output

```text
################################################

Yes, I know MS Dhoni.

Mahendra Singh Dhoni is one of the most successful captains in the history of cricket...
```

---

## Concepts Covered

- Environment Variables
- Groq SDK
- Chat Completions API
- User Messages
- Model Selection
- API Authentication
- Prompt → Response Lifecycle

---

## Learning Outcome

After completing Day 1, you should understand:

- How an LLM API call works
- How to authenticate using an API key
- How to send prompts to an LLM
- How to retrieve the generated response
- The role of `model`, `messages`, and `role` in a chat completion request

---

## Next Step

**Day 2:** Learn about **System Prompts & Temperature** and how they influence an LLM's behavior.