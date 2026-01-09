def is_palindrome(text):
    cleaned_text = text.replace(" ", "").lower()
    return cleaned_text == cleaned_text[::-1]

if __name__ == "__main__":
    user_input = input("Enter a string: ")
    
    if is_palindrome(user_input):
        print("The given string is a Palindrome")
    else:
        print("The given string is NOT a Palindrome")