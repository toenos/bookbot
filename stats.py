def get_num_words(book_text):
    num_words = len(book_text.split())
    # print(f"Found {num_words} total words")
    return num_words

def get_char_count(book_text):
    char_count_dict = {}
    for char in book_text:
        c = char.lower()
        if c not in char_count_dict:
            char_count_dict[c] = 0
        char_count_dict[c] += 1
    return char_count_dict

def sort_char_count(charCount):
    items = []
    for k, v in charCount.items():
        items.append({"char": k, "num": v})
    items.sort(reverse=True, key=sort_on)
    return items

def sort_on(item):
    return item["num"]