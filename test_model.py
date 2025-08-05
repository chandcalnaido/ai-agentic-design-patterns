import requests
import json

# Test direct API call to Ollama
def test_ollama_model():
    url = "http://localhost:11434/v1/chat/completions"
    
    payload = {
        "model": "gemma3n:e4b",
        "messages": [
            {
                "role": "user",
                "content": "What model are you? Please respond with just your model name."
            }
        ],
        "stream": False
    }
    
    try:
        response = requests.post(url, json=payload)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.json()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    print("Testing direct Ollama API call...")
    test_ollama_model() 