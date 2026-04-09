def get_num_words(book_text: str) -> None:
    print(f"Found {len(book_text.split())} total words")

def get_word_dict(book_text: str) -> dict:
    d = {}
    for c in book_text.lower():
        if c not in d:
            d[c] = 1
        else:
            d[c] += 1
    return d

def _sort_on(d: dict) -> int:
    return d["num"]

def get_word_list(word_dict: dict) -> list:
    l = []
    for k in word_dict:
        if k.isalpha():
            l.append({"char": k, "num": word_dict[k]})
    l.sort(reverse=True, key=_sort_on)
    return l

