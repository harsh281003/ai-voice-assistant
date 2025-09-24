from openai import OpenAI
 
# pip install openai 
# if you saved the key under a different environment variable name, you can do something like:
client = OpenAI(
  api_key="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",
)

completion = client.chat.completions.create(
  model="gpt-3.5-turbo",
  messages=[
    {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud"},
    {"role": "user", "content": "what is coding"}
  ]
)

print(completion.choices[0].message.content)