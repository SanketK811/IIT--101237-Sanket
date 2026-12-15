sentence =input("inter a sentence: ")
characters = len(sentence)

words = sentence.split()
word_count = len(words)

vowels = 0

for ch in sentence:
    if ch.lower() in "aeiou":
        vowels += 1

# Display results
print("Number of characters:", characters)
print("Number of words:", word_count)
print("Number of vowels:", vowels)