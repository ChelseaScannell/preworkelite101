print("Welcome to my chatbot!")

name = input("What is your name? ")
age = input(f"Hello {name}! How old are you? ")

print(f"Welcome {name}, you're {age}? Lovely! How may I assist you today?")
print("\nPlease choose from the options below:")
print("1. Placeholder Option 1\n2. Placeholder Option 2\n3. Placeholder Option 3\n4. Exit the chat")

option = input("Enter your chosen number: ")

if option == '4':
    print(f'Goodbye {name}, have a great day!')