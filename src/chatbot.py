from ollama import chat
print("Local LLM chatbot")
print("Type exit to quit")
print("Type /clear to clear the conversation history")
print("-"*20)

messages=[]
while True:
    user_message=input("You:").strip()
    if user_message.lower()=='exit':
        print("Good Bye!!")
        break
    if user_message.lower()=="/clear":
        messages.clear()
        print("conversation history cleared")
        print("-"*20)
        continue
    messages.append({
        "role":"user",
        "content":user_message
    })
    try:
        response=chat(
            model="llama3.2:1b",
            messages=messages
        
        )
        assistant_message=response.message.content
        messages.append(
            {
                "role": "assistant",
                "content":assistant_message
            }
        )

        print("chatbot: ", response.message.content)
        print("-"*20)
    except Exception as e:
        print("Error connecting local LLM ollama:",e)

