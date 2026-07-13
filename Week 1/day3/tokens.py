import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")


client=Groq(api_key=my_api_key)

model="llama-3.3-70b-versatile"
role="user"
prompt1 = "hi"
prompt2 = "explain the concept of quantum computing in simple terms."
prompt3= "are you a human or an AI?"

prompts = [prompt1, prompt2, prompt3]
prompts = [prompt1, prompt2, prompt3]
for prompt in prompts:
    message = {
        "role": "user",
        "content": prompt
    }
    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages, temperature=2, max_tokens=50)
    usage = response.usage
    print(f"Prompt: {prompt} --> Tokens used: {usage.total_tokens} Finish Reason: {response.choices[0].finish_reason}")
    #answer = response.choices[0].message.content
    #print(answer)