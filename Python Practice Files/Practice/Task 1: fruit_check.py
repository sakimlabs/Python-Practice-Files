# fruits_list থেকে duplicate remove করুন (set ব্যবহার করে)
# প্রতিটা fruit check করুন:
# যদি favorite_fruits এ থাকে → "I like <fruit>"
# না থাকলে → "I don't like <fruit>"

fruits_list = ["apple", "banana", "apple", "mango"]

favorite_fruits = ("apple", "mango")

unique_fruits = set(fruits_list)

for fruit in unique_fruits:
    if fruit in favorite_fruits:
        print("I like:", fruit)
    else:
        print("I don't like:", fruit)   