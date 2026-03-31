import requests

url = "https://api.meaningcloud.com/sentiment-2.1"

payload={
    'key': 'fa2a1d580f8b1e0d5a64ef9ea77d9aef',
    'txt': 'I feel blue today',
    'lang': 'en',  # 2-letter code, like en es fr ...
}

response = requests.post(url, data=payload, verify=False)

print('Status code:', response.status_code)
print(response.json())