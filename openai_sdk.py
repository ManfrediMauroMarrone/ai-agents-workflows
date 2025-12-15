from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

#cerca in automatico la variabile d'ambiente OPENAI_API_KEY
client = OpenAI()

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
    #la cosa migliore sarebbe utilizzare un few-shot prompt, cioè fornire esempi di post ben fatti per migliorare la qualità della risposta.

    response = client.responses.create(
        model="gpt-5-mini",
        input=prompt
    )

    return response.output_text

def main():
    usr_input = input("What should the post be about? ")
    x_post = generate_x_post(usr_input)
    print("Generated X post:")
    print(x_post)

if __name__ == "__main__":
    main()
