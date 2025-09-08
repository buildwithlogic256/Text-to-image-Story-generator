import requests

def test_openai_key(api_key):
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    
    # Try to list models - this is a lightweight API call
    url = 'https://api.openai.com/v1/models'
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            print("✅ API key is valid!")
            print("Available models:", [model['id'] for model in response.json()['data'][:5]])
            return True
        else:
            print("❌ API key validation failed:")
            print(response.json())
            return False
    except Exception as e:
        print("❌ Error testing API key:", str(e))
        return False

if __name__ == "__main__":
    api_key = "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"
    test_openai_key(api_key)
