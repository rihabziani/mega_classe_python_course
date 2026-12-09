#Pour afficher le path dans le quel on doit créer le fichier sample.txt
from pathlib import Path
print(Path.cwd())
#Exo 1 Count words and lines in a file
def count_words_and_lines(filename):
    try:
        with open(filename,"r") as file:
            lines=file.readlines()
            line_count=len(lines)
            word_count =sum(len(line.split()) for line in lines)

            print(f"Number of lines: {line_count}")
            print(f"Number of words: {word_count}")
    except FileNotFoundError:
        print(f"File {filename} not found")


#Il fallait créer le fichier dans le folder mega_classe_python_course

count_words_and_lines("sample.txt")

#Exercise 2 : Write and read a list of items
def write_item_to_file(filename, items):
    with open(filename, "w") as file:
        for item in items:
            file.write(item+"\n")

def read_items_from_file(filename):
    try:
        with open(filename,"r") as file:
            items=file.readlines()
            print("Items in the file:")
            for item in items:
                print(item.strip())
    except FileNotFoundError:
        print(f"File {filename} not found")

fruits=["Apple", "Banana","Cherry","Dates"]
write_item_to_file("fruits.txt", fruits)
read_items_from_file("fruits.txt")