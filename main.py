# PALINDROME CHECKER IN PYTHON"

import string

print("Welcome to Palindrome Checker! 🔍")

while True:
    text=input("Enter text or number: ")
    # Remove whitesapce and punctuation
    text=''.join(ch for ch in text if ch.isalnum())

    if text==text[::-1]:
        print("Palindrome! ✅")
    else:
        print("Not a palindrome ❌")
    # ask to user check another text?
    again=input("Do you want to check another! (y/n): ")
    if again!='y':
        print("Goodbye! 👋")
        break


