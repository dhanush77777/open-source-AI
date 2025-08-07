import os
import requests

# Set your token
os.environ['HF_TOKEN'] = ''

url = "https://router.huggingface.co/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {os.environ['HF_TOKEN']}",
    "Content-Type": "application/json"
}

data = {
    "model": "openai/gpt-oss-20b",
    "messages": [
        {
            "role": "user",
            "content": "my email address is saidhanush4422@gmail.com"
        },
        {
            "role": "system",
            "content": "You are a helpful assistant.And return only the useful information like name , email, phone number, address etc. Do not return any other information."
        }
    ]
}

response = requests.post(url, headers=headers, json=data)

if response.status_code == 200:
    result = response.json()
    print(result['choices'][0]['message']['content'])
else:
    print(f"Error: {response.status_code}")
    print(response.text)