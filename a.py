from google import genai 
import config

client = genai.Client(api_key=config.GEMINI_API_KEY)



def ask_gemini(prompt:str) -> str:
    response = client.models.generate_content(model="gemini-2.5-flash",content=prompt,)

    return response.text


if __name__ == "__main__":
    user_prompt = input("Enter your prompt for Gemini: ")
    answer = ask_gemini(user_prompt)
    print("Gemini's Response:",answer)