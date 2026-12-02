def is_palindrome(word):
    reversed_word = word[::-1]

    if word.lower() == reversed_word.lower():
        return True
    else:
        return False

words = ["level", "python", "radar", "hello"]
for word in words:
    result = is_palindrome(word)
    print(word, ":", result)
print(is_palindrome("Madam"))