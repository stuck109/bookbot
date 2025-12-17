import sys
from stats import count_words, count_chars

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

if len(sys.argv) < 2:
    print(f"Usage: python3 main.py <path_to_book>")
    sys.exit(1)

book = sys.argv[1]
text = get_book_text(book)
chars = count_chars(text)

def sort_on(items):
    return items["num"]

# Convert char counts to list of dicts for sorting
char_list = []
for char, count in chars.items():
    char_list.append({"char": char, "num": count})

char_list.sort(reverse=True, key=sort_on)
#print(char_list)

print("============ BOOKBOT ============")
print(f"Analyzing book found at {book}...")
print("----------- Word Count ----------")
print(f"Found {count_words(text)} total words")
print("--------- Character Count -------")
for item in char_list:
    if item['char'].isalpha():
        print(f"    {item['char']}: {item['num']}")
print("============= END ===============")

#{count_words(text)} total words")
#print(chars) 

