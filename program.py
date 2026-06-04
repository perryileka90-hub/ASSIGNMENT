import os

print(os.getcwd()) 

file = open("dummy.txt", "r")
text = file.read().lower()
file.close()

punctuations = ".,!?;:-()\"'"

punctuation_count = 0

for p in punctuations:
    punctuation_count += text.count(p)
    text = text.replace(p, "")

words = text.split()

less_than_5 = 0
five_letters = 0
six_letters = 0
seven_letters = 0
more_than_7 = 0

for word in words:
    if len(word) < 5:
        less_than_5 += 1
    elif len(word) == 5:
        five_letters += 1
    elif len(word) == 6:
        six_letters += 1
    elif len(word) == 7:
        seven_letters += 1
    else:
        more_than_7 += 1

print("less than 5 letters:", less_than_5)
print("5 letters:", five_letters)
print("6 letters:", six_letters)
print("7 letters:", seven_letters)
print("more than 7 letters:", more_than_7)


word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print("\nRepeated words:")
for word in word_count:
    if word_count[word] > 1:
        print(word, ":", word_count[word])

vowels = "aeiou"
vowels_words = []

for word in words:
    if word[0] in vowels:
        vowels_words.append(word)

print("\nWords starting with vowels:")
print(vowels_words)
print("Count:", len(vowels_words))

print("\nTotal words:", len(words))

sentence_count = 0
for ch in open("dummy.txt").read():
    if ch in ".!?":
        sentence_count += 1

print("Total sentences:", sentence_count)
print("Total punctuation marks:", punctuation_count)


groups = {}

for word in words:
    first = word[0]

    if first not in groups:
        groups[first] = []

    if word not in groups[first]:
        groups[first].append(word)

print("\nWords grouped by starting alphabet:")
for letter in sorted(groups):
    print(letter, ":", groups[letter])