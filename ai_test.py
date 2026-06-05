from google import genai

client = genai.Client(api_key="AIzaSyBV_NmGbrIZVi4Mtqzzb3zN9f4uVGECcJM")

response = client.models.generate_content(
    model="gemini-1.5-flash",
    contents="Hãy giới thiệu Honda Vision"
)

print(response.text)