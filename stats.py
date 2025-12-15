def get_num_words(text):
    words = text.split()
    return len(words)

def get_num_for_each_char(text):
    num_chars = {}
    for char in text:
        char = char.lower()
        if char not in num_chars:
            num_chars[char] = 1
        else:
            num_chars[char] += 1
    return num_chars

def get_sorted_char_nums(num_chars):
    chars_list = []
    for key, value in num_chars.items():
        chars_list.append({'char': key, 'num': value})
    chars_list.sort(reverse=True, key=sort_on)
    return chars_list

def sort_on(item):
    return item['num']