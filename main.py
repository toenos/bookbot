import sys
from stats import get_num_words, get_char_count, sort_char_count

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    path_to_bookfile = sys.argv[1]
    book_text = get_book_text(path_to_bookfile)
    get_num_words(book_text) # print al de word count binnen in de functie
    char_count = get_char_count(book_text)
    print(char_count)
    
    sorted_charcount = sort_char_count(char_count)

    print("--------- Character Count -------")
    for item in sorted_charcount:
        ch = item["char"]
        if ch.isalpha():
            print(f"{ch}: {item['num']}")
main()
