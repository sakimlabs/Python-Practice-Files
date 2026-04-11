# numbers = [5,10,15,20,25,30]

# List থেকে সব even number এর sum বের করুন
numbers = [5,10,15,20,25,30]
total=0
for x in numbers:
    if x % 2 ==0:
        total+=x
print(total)        
