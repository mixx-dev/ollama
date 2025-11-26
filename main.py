from ollama import Client

client = Client()

response = client.generate(model='gemma3:1b', prompt='what ia phyton')

print(response['response'])