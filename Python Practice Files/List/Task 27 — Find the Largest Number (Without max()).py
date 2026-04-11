# numbers = [10,15,20,25,30,35,40]

# max() ব্যবহার না করে list এর সবচেয়ে বড় number বের করুন।

numbers = [10,15,20,25,30,35,40]
largest=numbers[0]

for i in numbers:
    if i>largest:
        largest=i
print(largest)