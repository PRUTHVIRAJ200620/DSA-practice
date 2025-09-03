def is_palindrome(s):
    s = s.lower().replace(" ", "")  # Normalize the string
    return s == s[::-1]

# Example usage
text = input("Enter a string: ")
if is_palindrome(text):
    print("It's a palindrome!")
else:
    print("It's not a palindrome.")
