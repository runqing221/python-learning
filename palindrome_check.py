text = input("Enter a word or sentence: ")
cleaned_text = text.lower().replace(" ", "")
reversed_text = cleaned_text[::-1]

print("Original:", text)
print("Reversed:", reversed_text)

if cleaned_text == reversed_text:
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")
