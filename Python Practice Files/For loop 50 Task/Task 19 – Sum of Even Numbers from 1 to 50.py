
#👉 for loop ব্যবহার করে 1 থেকে 50 পর্যন্ত সব even number এর sum বের করুন

total= 0
for x in range (1,51):
    if x %2 == 0:
        total+= x
print(total)        