import requests

def query_ollama(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "tinyllama",
                "prompt": prompt,
                "stream": False
            }
        )

        if response.status_code != 200:
            return f"Error: {response.status_code}, {response.text}"

        return response.json()["response"]

    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    user_input = input("Enter prompt: ")
    print(query_ollama(user_input))