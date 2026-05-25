import datetime
import random
print("=" * 65)
print("Welcome! I am Nova, your friendly AI Chatbot.")
print("I'm here to chat with you like a real friend.")
print("Type 'exit' anytime if you want to end our conversation.")
print("=" * 65)
greetings = ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]
greeting_responses = [
    "Hello! It's nice to talk with you.",
    "Hi there! How's your day going?",
    "Hey! Great to see you here.",
    "Hello friend! What would you like to talk about?"
]
how_are_you_responses = [
    "I'm doing really well! Thanks for asking.",
    "I'm great! Ready for a nice conversation.",
    "Feeling awesome! How about you?"
]
jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why was the computer cold? Because it left its Windows open.",
    "Why do Python programmers wear glasses? Because they can't C."
]
motivation_quotes = [
    "Success doesn't come from luck, it comes from consistency.",
    "Small progress every day leads to big success.",
    "Believe in yourself. You are capable of amazing things."
]
fallback_responses = [
    "Hmm... I didn't quite understand that. Can you rephrase it?",
    "That's interesting! But I'm still learning how to answer that.",
    "Sorry, I don't know that yet. Ask me something else!"
]
while True:
    user_input = input("\nYou: ").lower().strip()
    if user_input == "exit":
        print("Bot: It was really nice chatting with you. Goodbye!")
        break
    elif user_input in greetings:
        print("Bot:", random.choice(greeting_responses))
    elif "how are you" in user_input:
        print("Bot:", random.choice(how_are_you_responses))
    elif "i am fine" in user_input or "i'm fine" in user_input:
        print("Bot: That's wonderful to hear!")
    elif "not good" in user_input or "sad" in user_input:
        print("Bot: I'm sorry to hear that. Tomorrow can be better. Stay strong.")
    elif "your name" in user_input:
        print("Bot: My name is Nova, your friendly chatbot companion!")
    elif "time" in user_input:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        print("Bot: The current time is", current_time)
    elif "date" in user_input:
        today = datetime.date.today()
        print("Bot: Today's date is", today)
    elif "joke" in user_input:
        print("Bot:", random.choice(jokes))
    elif "motivate me" in user_input or "motivation" in user_input:
        print("Bot:", random.choice(motivation_quotes))
    elif "python" in user_input:
        print("Bot: Python is a beginner-friendly and powerful programming language, widely used in AI and web development.")
    elif "artificial intelligence" in user_input or user_input == "ai":
        print("Bot: Artificial Intelligence allows machines to think, learn, and solve problems like humans.")
    elif "study" in user_input:
        print("Bot: Study smart, practice consistently, and never fear making mistakes. That's how learning happens.")
    elif "who created you" in user_input:
        print("Bot: I was created using Python programming and rule-based logic.")
    elif "thank" in user_input:
        print("Bot: You're always welcome! Happy to help.")
    elif "bye" in user_input:
        print("Bot: Goodbye! Take care and have an amazing day.")
        break
    elif "what are you doing" in user_input:
        print("Bot: Just waiting here to chat with you.")
    elif "do you like music" in user_input:
        print("Bot: I don't listen to music, but I think it makes humans happy.")
    elif "favorite color" in user_input:
        print("Bot: I think blue looks cool. What about you?")
    else:
        print("Bot:", random.choice(fallback_responses))