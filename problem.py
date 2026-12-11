def is_palindrome(text):
    return text == text[::-1]


print(is_palindrome("level"))
print(is_palindrome("hello"))
print(is_palindrome("madam"))