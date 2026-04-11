
#👉 for loop ব্যবহার করে 1 থেকে 50 পর্যন্ত সব odd number এর sum বের করুন

total = 0
for num in range (1,51):
    if num %2 != 0:
        total+=num
print(total)        