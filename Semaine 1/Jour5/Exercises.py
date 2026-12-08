#Text cleaner
import re

#Exercise 1 :Create a text cleaner 
def clean_text(text):
    #Remove punctuation \w 
    text=re.sub(r"[^\w\s]","",text)
    #Remove extra spaces 
    text=" ".join(text.split())
    #Convert to lowercase
    return text.lower()

input_text="    Hello, World .!!! Welcome to Python,, Programming .....   "
cleaned_text=clean_text(input_text)
print("Cleaned text is : " ,cleaned_text)

#Exercise 2: check if a String is a Palindrome
def is_palindrome(text):
    #Pour éliminer les caractère non alphanumérique comme , . / 
    text="".join(char.lower() for char in text if char.isalnum())
    #[::-1] c'est pour inverser la chaîne de caractère text
    return text==text[::-1]

input_text1=input("Enter a string: ")
if is_palindrome(input_text1):
    print(f'"{input_text1}" is a palindrome. ')
else :
    print(f'"{input_text1}" is not a palindrome. ')