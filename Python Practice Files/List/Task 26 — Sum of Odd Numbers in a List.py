# numbers = [10,15,20,25,30,35,40]

# list এর সব odd number এর sum print করুন।

numbers = [10,15,20,25,30,35,40]
total=0
for x in numbers:
    if x %2 != 0:
        total+=x
print(total)        
