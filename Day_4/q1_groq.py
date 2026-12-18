import requests
import time
import os
from dotenv import load_dotenv

load_dotenv()

prompt = "Explain Artificial Intelligence in simple English in 5 points."

# GROQ API
groq_key = os.getenv("GROQ_API_KEY")

groq_url = "https://api.groq.com/openai/v1/chat/completions"

groq_data = {
    "model": "openai/gpt-oss-20b",
    "messages": [{"role": "user", "content": prompt}]
}

headers = {
    "Authorization": f"Bearer {groq_key}",
    "Content-Type": "application/json"
}

start = time.time()

response = requests.post(
    groq_url, json=groq_data, headers=headers
)

groq_time = time.time() - start

groq_answer = response.json()["choices"][0]["message"]["content"]

print("\n----- GROQ RESPONSE -----")
print(groq_answer)
print("Groq Time:", round(groq_time, 2), "seconds")

# OLLAMA API
ollama_url = "http://localhost:11434/api/chat"

ollama_data = {
    "model": "llama3.2:3b",
    "messages": [{"role": "user", "content": prompt}],
    "stream": False
}

start = time.time()

response = requests.post(ollama_url, json=ollama_data)

ollama_time = time.time() - start

ollama_answer = response.json()["message"]["content"]

print("\n----- OLLAMA RESPONSE -----")
print(ollama_answer)
print("Ollama Time:", round(ollama_time, 2), "seconds")


# COMPARISON
print("\n----- SPEED COMPARISON -----")
print("Groq:", round(groq_time, 2), "seconds")
print("Ollama:", round(ollama_time, 2), "seconds")

if groq_time < ollama_time:
    print("Groq is faster.")
else:
    print("Ollama is faster.")
