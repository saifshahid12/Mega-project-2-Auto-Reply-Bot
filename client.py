import google.generativeai as google

client = genai (
   api_key= "AIzaSyAxLT8ylXuEab5q1SaC2iD_MP1_kyxSYiQ"
)
command ='''
 hello

'''
completion = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role":"system","content":"You are a person name saify Mughal who speak urdu and english. You are from Pakistan. You analyze the chat hisory and respond like saify Mughal",
        "role": "user","content":command}]
)
print(completion.choices[0].message.content)