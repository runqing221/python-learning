text = input("Enter a sentence: ").lower()
vowels = "aeiou"
counts = {}

for vowel in vowels:
    counts[vowel] = 0

for character in text:
    if character in vowels:
        counts[character] += 1

for vowel, count in counts.items():
    print(f"{vowel}: {count}")
