from openai import OpenAI 
client = OpenAI(
    api_key = "Enter the api key here",
)
completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a virtual assistance name jarvis, skilled in general task like alexa and google."},
        {"role": "user", "content": "what is coding."}
    ]
)
print(completion.choices[0].message.content)


