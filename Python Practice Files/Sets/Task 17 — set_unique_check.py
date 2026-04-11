# numbers = [1, 2, 3, 4, 5, 5]
# Task:
# check if the list has duplicates or not
# if duplicate থাকে → print "Duplicate found"
# না থাকলে → print "All unique"
numbers = [1, 2, 3, 4, 5, 5]
if len(numbers) != len(set(numbers)):
    print("Duplicate found")
else:
    print("All unique")    