# function name: check_item
# parameter: item
# use: list + if-else
# item list-এ থাকলে → "Found"
# না থাকলে → "Not Found"
fruits = ["apple", "banana", "mango"]

def check_item (item):
    if item in fruits:
        print("Found")
    else:
        print("Not Found")
check_item ("apple")            