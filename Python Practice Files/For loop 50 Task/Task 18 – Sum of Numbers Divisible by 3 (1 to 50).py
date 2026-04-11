
#👉 for loop + if condition ব্যবহার করে 1 থেকে 50 পর্যন্ত যেসব সংখ্যা 3 দিয়ে divisible তাদের sum বের করুন

sum =0

for i in range (1,51):
    if i %3 == 0:
        sum +=i
print(sum)        
