# Requirement:
# function name: check_unique
# parameter: items
# use: set
# Logic:
# যদি list-এ duplicate থাকে → print "Duplicate Found"
# না থাকলে → print "All Unique"
fruits = ["apple", "banana", "mango", "apple", "orange"]

def check_unique (items):
    if len(items) != len(set(items)):
        print("Duplicate Found")
    else:
        print("All Unique")    

check_unique(fruits)    

