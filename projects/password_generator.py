import secrets
import string
import random

letters=string.ascii_letters
digits=string.digits
special_characters=string.punctuation

selection_list=letters+digits+special_characters

password_len=10

password=''
for i in range(password_len):
    password+=random.choice(selection_list)

print("Generated password:",password)