import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
groq_api_key = os.getenv('GROQ_API_KEY')

if not groq_api_key:
    raise ValueError('Groq Api Key not found!')

client = Groq(api_key=groq_api_key)

model = "llama-3.3-70b-versatile"

role = "user"

#3 prompts
promp1 = "Hi"
prompt2="Explain time travel in detail under 100 words."
prompt3="Write a 1000 word essay on machine learning."

prompts = [promp1, prompt2, prompt3]

for prompt in prompts:
    message = {"role": role, "content": prompt}
    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages, max_tokens=50)
    usage = response.usage

    print(f"Prompt:{prompt}=> Prompt Tokens:{usage.prompt_tokens} => Completion Tokens:{usage.completion_tokens} => Total Tokens:{usage.total_tokens}, Finish Reason:{response.choices[0].finish_reason}")
    # print(response)
    # print('################################################')
    # answer = response.choices[0].message.content
    # print(answer)

# content = "Suggest a name for my food company."

# #SYSTEM
# message_system = {"role": "system", "content": "You are a brand manager who suggests name for my food company. Name should be in one word. Suggest only one name."}

# message = {"role": role, "content": content}

# messages = [message_system,message]

# response = client.chat.completions.create(model=model, messages=messages, temperature=2)

# print(response)

# print('################################################')

# answer = response.choices[0].message.content

# print(answer)