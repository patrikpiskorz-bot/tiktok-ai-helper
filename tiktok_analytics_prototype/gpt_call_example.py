# gpt_call_example.py
# Example showing how to call GPT-5 (replace endpoint + key with yours).
# pip install openai (or use requests if your org uses a different client)
import os, json, requests

# Replace with your actual endpoint and API key
GPT5_API_URL = os.environ.get('GPT5_API_URL', 'https://api.openai.com/v1/chat/completions')
GPT5_API_KEY = os.environ.get('OPENAI_API_KEY', '<PUT_KEY_IN_ENV>')

def call_gpt5(prompt, system='You are a TikTok growth analyst for faceless accounts'):
    headers = {
        'Authorization': f'Bearer {GPT5_API_KEY}',
        'Content-Type': 'application/json'
    }
    body = {
        'model': 'gpt-5',  # example name, replace with actual model id
        'messages': [
            {'role': 'system', 'content': system},
            {'role': 'user', 'content': prompt}
        ],
        'max_tokens': 1000,
        'temperature': 0.2
    }
    r = requests.post(GPT5_API_URL, headers=headers, json=body)
    r.raise_for_status()
    return r.json()

if __name__ == '__main__':
    example_prompt = 'Here are parsed metrics: views=12000, likes=900, avg_watch_time_seconds=9, duration_seconds=15. Give a 1-paragraph action plan.'
    resp = call_gpt5(example_prompt)
    print(json.dumps(resp, indent=2))
