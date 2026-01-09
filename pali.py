import sys

if len(sys.argv) < 2:
    print("Usage: python pali.py <string>")
    sys.exit(1)

user_input = sys.argv[1]

if user_input == user_input[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")
