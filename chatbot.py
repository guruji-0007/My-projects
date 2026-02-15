import random
responses = {
    "greeting": [
        "Hello! How can I help you today?",
        "Hi there! What can I do for you?",
        "Hey! Need help with something?"
    ],
    "order_status": [
        "Please provide your order ID to check the status.",
        "Sure! Can you share your order number?"
    ],
    "refund": [
        "I’m sorry to hear that. Can you share your order ID for refund processing?",
        "Refunds usually take 5–7 business days once approved."
    ],
    "payment_issue": [
        "Could you tell me what problem you’re facing with the payment?",
        "If money was deducted but order not placed, it’ll be refunded automatically in 3–5 days."
    ],
    "goodbye": [
        "Thank you for chatting with us!",
        "Have a great day! 😊",
        "Bye! Feel free to contact us again."
    ],
    "default": [
        "I’m sorry, I didn’t understand that. Could you please rephrase?",
        "Hmm... I’m not sure I follow. Can you explain more?"
    ]
}
def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hi" in user_input or "hello" in user_input:
        return random.choice(responses["greeting"])
    elif "order" in user_input and "status" in user_input:
        return random.choice(responses["order_status"])
    elif "refund" in user_input:
        return random.choice(responses["refund"])
    elif "payment" in user_input or "money" in user_input:
        return random.choice(responses["payment_issue"])
    elif "bye" in user_input or "thank" in user_input:
        return random.choice(responses["goodbye"])
    else:
        return random.choice(responses["default"])
print("🤖 Chatbot: Hello! I'm your customer service assistant. Type 'bye' to exit.")

while True:
    user_input = input("You: ")
    if "bye" in user_input.lower():
        print("🤖 Chatbot:", random.choice(responses["goodbye"]))
        break
    print("🤖 Chatbot:", chatbot_response(user_input))
