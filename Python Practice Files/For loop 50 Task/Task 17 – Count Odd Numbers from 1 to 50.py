
#👉 for loop ব্যবহার করে 1 থেকে 50 পর্যন্ত মোট কতগুলো odd number আছে তা count করুন
total = 0
for i in range (1,51):
    if i %2 != 0:
        total+=1
print(total)        