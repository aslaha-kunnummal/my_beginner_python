import random
import string
from datetime import datetime

BOT_NAME = "PyBot"
BYE_WORDS = ["bye", "goodbye", "see you", "exit", "quit"]

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the Python programmer wear glasses? Because he couldn't C!",
    "There are 10 kinds of people: those who understand binary and those who don't.",
]


def clean_text(text):
    """Make the text easy to compare: lowercase, no punctuation, no extra spaces."""
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))  # remove ? ! . , ' etc.
    return " ".join(text.split())  # remove extra spaces


def contains(message, phrases):
    """Return True if the message contains any of the phrases as whole words."""
    padded = f" {message} "
    for phrase in phrases:
        if f" {phrase} " in padded:
            return True
    return False


def get_reply(message):
    """Return the bot's reply for one cleaned message."""
    if message == "":
        return "Please type something."
    elif contains(message, BYE_WORDS):
        return "Goodbye! Have a great day!"
    elif contains(message, ["how are you", "how are you doing", "hows it going", "whats up"]):
        return "I'm fine, thanks! How about you?"
    elif contains(message, ["your name", "who are you"]):
        return f"I'm {BOT_NAME}, a simple chatbot made with Python."
    elif contains(message, ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]):
        return "Hi!"
    elif contains(message, ["thanks", "thank you"]):
        return "You're welcome!"
    elif contains(message, ["help", "what can you do"]):
        return "I can chat, tell the time and date, and tell jokes. Try: how are you, what time is it, tell me a joke."
    elif contains(message, ["how old are you", "your age"]):
        return "I'm just a program, so I don't have an age!"
    elif contains(message, ["who made you", "who created you", "who built you"]):
        return "I was built with Python as a learning project."
    elif contains(message, ["are you a robot", "are you human", "are you real"]):
        return "I'm a rule-based chatbot, not a human."
    elif contains(message, ["where do you live", "where are you from"]):
        return "I live inside your computer!"
    elif contains(message, ["time", "what time is it"]):
        return "The time is " + datetime.now().strftime("%I:%M %p") + "."
    elif contains(message, ["date", "what day is it", "todays date"]):
        return "Today is " + datetime.now().strftime("%A, %d %B %Y") + "."
    elif contains(message, ["joke", "funny"]):
        return random.choice(JOKES)
    elif contains(message, ["im fine", "i am fine", "im good", "i am good", "im great", "i am great"]):
        return "Glad to hear that!"
    else:
        return "Sorry, I don't understand that. Type 'help' to see what I can do."


def chat():
    """Run the chat until the user says bye."""
    print(f"{BOT_NAME}: Hi! I'm {BOT_NAME}. Type 'help' for ideas or 'bye' to leave.")

    while True:
        user_message = clean_text(input("You: "))
        reply = get_reply(user_message)
        print(f"{BOT_NAME}:", reply)

        if contains(user_message, BYE_WORDS):
            break


if __name__ == "__main__":
    chat()
