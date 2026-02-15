
print("Chatbot: Hello! Main ek simple chatbot hoon.")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["hi", "hello"]:
        print("Chatbot: Hi! Kaise ho?")
    elif user_input.lower() in ["good", "fine", "mast"]:
        print("Chatbot: Accha sunao, aaj kya plan hai?")
        
    elif user_input.lower() in ["kya tum mujhe madad kar sakte ho?", "can you help me"]:
        print("Chatbot: Haan bilkul! Aapko kis cheez mein madad chahiye?")
    elif user_input.lower() in ["open youtuve", "youtube khol do"]:
        print("Chatbot: Opening YouTube for you... 🎥")
        
    elif user_input.lower() in ["thank you", "thanks"]:
        print("Chatbot: NO PROBLEM! 😊" , "that my job" )
    elif user_input.lower() in ["bye", "exit", "quit"]:
        print("Chatbot: Bye! Fir milte hain 👋")
        break
    else:
        print("Chatbot: Sorry, mujhe ye samajh nahi aaya 😅")