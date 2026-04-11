
# List থেকে minimum number বের করুন
numbers = [5,10,15,20,25,30]
small=numbers[0]
for x in numbers:
    if x < small:
        small=x
print(small)        