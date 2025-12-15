import sys
from stats import get_num_words, get_num_for_each_char, get_sorted_char_nums

def get_book_text(file_path):
    with open(file_path) as book:
        return book.read()

def main():
    if len(sys.argv) != 2:
        print('Usage: python3 main.py <path_to_book>')
        sys.exit(1)
    file_path = sys.argv[1]
    book_text = get_book_text(file_path)
    num_words = get_num_words(book_text)
    num_chars = get_num_for_each_char(book_text)

    print('============ BOOKBOT ============')
    print(f'Analyzing book found at {file_path}')
    print('----------- Word Count ----------')
    print(f'Found {num_words} total words')
    print('--------- Character Count -------')
    
    for char in get_sorted_char_nums(num_chars):
        if not char['char'].isalpha():
            continue
        print(f'{char['char']}: {char['num']}')

    print('============= END ===============')

main()