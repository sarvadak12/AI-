import nltk
from nltk.tokenize import word_tokenize
import random
nltk.download('punkt')

# Knowledge base (dictionary)
responses = {
    "greeting": {
        "keywords": ["hello", "hi", "hey"],
        "responses": ["Hello!", "Hi there!", "Hey!"]
    },
    "status": {
        "keywords": ["how", "are", "you"],
        "responses": ["I'm doing great!", "All good!", "I'm fine!"]
    },
    "name": {
        "keywords": ["name"],
        "responses": ["I am a smart chatbot.", "You can call me ChatBot."]
    },
    "help": {
        "keywords": ["help"],
        "responses": ["I can chat with you!", "Ask me something simple."]
    },
    "bye": {
        "keywords": ["bye", "exit"],
        "responses": ["Goodbye!", "See you later!"]
    }
}

print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ").lower()
    words = word_tokenize(user)
    #print("tokenize : " , words)
    found = False

    for intent in responses.values():
        if any(word in words for word in intent["keywords"]):
            print("Chatbot:", random.choice(intent["responses"]))
            found = True
            break

    if not found:
        print("Chatbot: Sorry, I didn't understand.")

    if "bye" in words:
        break