import sys

from stats import get_num_character, get_num_words, printpretty, sortdict


def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents


#


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    frankenstein_text = get_book_text(book_path)

    char_dict = get_num_character(frankenstein_text)

    print("============ BOOKBOT ============\n")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    get_num_words(frankenstein_text)
    print("--------- Character Count -------")
    printpretty(sortdict(char_dict))


main()
