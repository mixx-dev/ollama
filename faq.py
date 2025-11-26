import ollama

def academic_chatbot():
    messages = []
    
    print("Academic Bot: Hello! Ask me anything about university life or studies. (type 'exit' to quit.)")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() == 'exit':
            print("Academic Bot: Goodbye! Good luck with your studies! 📚")
            break
        
        messages.append({'role': 'user', 'content': user_input})
        
        # Use your custom model (assuming you ran: ollama create raul -f Modelfile)
        try:
            response = ollama.chat(model='raul', messages=messages)
            assistant_response = response["message"]["content"]
        except Exception as e:
            print(f"Error connecting to model: {e}")
            break
        
        print(f"Academic Bot: {assistant_response}")
        messages.append({'role': 'assistant', 'content': assistant_response})

if __name__ == "__main__":
    academic_chatbot()