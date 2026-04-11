# numbers = [10,15,20,25,30,35,40]

# list এর সব even number এর sum print করুন।

numbers = [10,15,20,25,30,35,40]
total =0
for i in numbers:
    if i % 2==0:
        total+=i
print(total)        