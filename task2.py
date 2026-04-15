# Task 2: Simple Chatbot

name = input("What is your name? ")

print(f"Hello {name}! Nice to meet you.")

feeling = input("How are you feeling today? ").lower()

if feeling == "good":
    print("That's great to hear! Keep smiling 😊")
elif feeling == "bad":
    print("Sorry to hear that. Hope things get better soon.")
else:
    print("Thanks for sharing. Have a nice day!")