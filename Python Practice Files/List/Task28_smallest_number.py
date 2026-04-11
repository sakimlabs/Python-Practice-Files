# numbers = [10,15,20,25,30,35,40]

# List থেকে smallest number বের করুন।
numbers = [10,15,20,25,30,35,40]
small=numbers[0]
for x in numbers:
    if x < small:
        small=x
print(small)        
