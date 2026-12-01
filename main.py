def count_words(sentence):
    words = sentence.split()
    return len(words)

def find_longest_word(sentence):
    words = sentence.split()

    if len(words) == 0:
        return "No words found"

    longest = words[0]

    for word in words:
        if len(word) > len(longest):
            longest = word

    return longest

def reverse_sentence(sentence):
    return sentence[::-1]

def check_prime(number):
    if number <= 1:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True


print("Sentence Analyzer and Prime Checker ")

sentence = input("\nEnter a sentence: ")

print("\nWord Count:", count_words(sentence))
print("Longest Word:", find_longest_word(sentence))
print("Reversed Sentence:", reverse_sentence(sentence))

number = int(input("\nEnter a number: "))

if check_prime(number):
    print(number, "is a prime number.")
else:
    print(number, "is not a prime number.")

input("\nPress Enter to close the program...")
