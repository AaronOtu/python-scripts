
def words_to_number(words):
    units = {
        "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4,
        "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
        "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13,
        "fourteen": 14, "fifteen": 15, "sixteen": 16,
        "seventeen": 17, "eighteen": 18, "nineteen": 19
    }
    
    tens = {
        "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
        "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90
    }

    multiples = {
        "hundred": 100,
        "thousand": 1000,
        "million": 1000000
    }

    words = words.lower().replace("-", " ").replace(" and", "").split()
    total = 0
    current = 0

    for word in words:
        if word in units:
            current += units[word]
        elif word in tens:
            current += tens[word]
        elif word == "hundred":
            current *= 100
        elif word in multiples:
            current *= multiples[word]
            total += current
            current = 0
        else:
            raise ValueError(f"Unknown word: {word}")

    return print(total + current)


number = input("Please enter a number in words: ")
words_to_number(number)