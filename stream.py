import ollama

message_data = [
    {
        'role': 'system',
        'content': 'You are a helpful academic assistant. You will help students about subjects, school policy, courses offered. Be precise and concise.'
    }
]

user_input = 'Explain how AI works.'
message_data.append({'role': 'user', 'content': user_input})

ai_response = ollama.chat(
    model='gemma3:1b',
    messages=message_data,
    stream=True
)

stream_reply = ""

for chunk in ai_response:
    print(chunk["message"]["content"], end="", flush=True)
    stream_reply += chunk["message"]["content"]

message_data.append({'role': 'assistant', 'content': stream_reply})
