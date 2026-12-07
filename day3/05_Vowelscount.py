# count_vowels(text) returns how many vowels are in the text.

def count_vowel(text):
    print(sum(ch in "aeiou" for ch in text.lower()))

count_vowel("Hello, My name is hamna")