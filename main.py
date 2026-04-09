import sys
from stats import get_num_words, get_word_dict, get_word_list

def arg_parser():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

def get_book_text(file_path: str) -> str:
    with open(file_path, encoding="utf-8-sig") as f:
        file_content = f.read()
    return file_content

def main():
    arg_parser()
    book_name = sys.argv[1]
    book_text = get_book_text(book_name)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_name}")
    print("----------- Word Count ----------")
    get_num_words(book_text)
    l = get_word_list(get_word_dict(book_text))
    print("--------- Character Count -------")
    for e in l:
        print(f"{e["char"]}: {e["num"]}")
    print("============= END ===============")


if __name__ ==  "__main__":
    main()