# Basically a Palindrome checker.

value=input("Enter a value: ")
if value==value[::-1]:
    print("It is palindrome.")
else:
    print("It is not palindrome.")
