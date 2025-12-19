def get_num_words(text):
    words = text.split()
    num_words = 0
    for i in range(len(words)):
        num_words += 1
    print(f"Found {num_words} total words")


def get_num_character(text):
    text = text.lower()
    character_dict = {}
    for char in text:
        if char in character_dict:
            character_dict[char] += 1
        else:
            character_dict[char] = 1
    return character_dict


def sort_on(dictionary):
    return dictionary["num"]


def sortdict(dict):
    dictionary_list = []

    # Loops through the dictionary items and appends them to the list
    for key, value in dict.items():
        # key is a letter
        # value is the number of times the letter appears
        if key.isalpha():
            dictionary_list.append({"char": key, "num": value})

    dictionary_list.sort(reverse=True, key=sort_on)
    for item in dictionary_list:
        print(f"{item['char']}: {item['num']}")
    return dictionary_list


def printpretty(sortdict):
    for item in sortdict:
        print(f"{item['char']}: {item['num']}")
