# 👉 for loop + if condition ব্যবহার করে 1 থেকে 100 পর্যন্ত যেসব সংখ্যা 5 দিয়ে divisible তাদের sum বের করুন
total= 0
for i in range (1,101):
    if i % 5 ==0:
        total+=i
print(total)        