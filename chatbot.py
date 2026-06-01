from google import genai

client = genai.Client(api_key="AIzaSyA7-uPG-W-p6SzA3Hz31khN2gVevPLxKtg")

def ask_ai(question):
    response = client.models.generate_content(
        model="gemma-4-26b-a4b-it",
        contents=question
    )

    return response.text