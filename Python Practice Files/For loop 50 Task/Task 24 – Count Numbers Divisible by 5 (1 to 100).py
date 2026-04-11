# 👉 for loop ব্যবহার করে 1 থেকে 100 পর্যন্ত যেসব সংখ্যা 5 দিয়ে divisible সেগুলোর count বের করুন
count=0
for i in range (1,101):
    if i %5 ==0:
        count+=1
print(count)        