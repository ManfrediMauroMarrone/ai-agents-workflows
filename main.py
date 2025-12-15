import requests
from dotenv import load_dotenv
import os

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")

def generate_x_post(topic: str) -> str:
    prompt = f"""
    You are an expert social media manager.
    Create a concise and engaging X (formerly Twitter) post about the topic provided by the user. Make sure the post is catchy and encourages interaction.
    Avoid using hashtags and too many emojis.
    Here is the topic:
    <topic>
    {topic}
    </topic>
    """

    payload = {
        "model": "gpt-5-mini",
        "input": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(
        "https://api.openai.com/v1/responses",
        json=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {openai_api_key}"
        }
    )

    print("Full response:", response.json().get("output", [{}])[1].get("content", [{}])[0].get("text", ""))  # Debug: stampa l'intera risposta

    # Struttura della risposta nel nuovo endpoint:
    # response.json().get("output", [{}])[1].get("content", [{}])[0].get("text", "")
    output = response.json().get("output", [])
    if output and "content" in output[1]:
        return output[1].get("content", [{}])[0].get("text", "")
    return "⚠️ Nessun testo generato"

def main():
    usr_input = input("What should the post be about? ")
    x_post = generate_x_post(usr_input)
    print("Generated X post:")
    print(x_post)

if __name__ == "__main__":
    main()
