def get_num_words(text):
    words = text.split()
    num_words = len(words)
    return num_words

def get_num_char(text):
    num_char = dict()
    text = text.lower()
    for char in text:
        if char in num_char:
            num_char[char] += 1
        else:
            num_char[char] = 1
    return num_char

def sort_on(item):
    return item["num"]

def sort_char(num_char):
    char_list = []
    for char, num in num_char.items():
        char_list.append({"char": char, "num": num})
    char_list.sort(key=sort_on, reverse=True)
    return char_list