
#👉 for loop + if condition ব্যবহার করে 1 থেকে 50 পর্যন্ত যেসব সংখ্যা 3 এবং 5 দুইটা দিয়েই divisible সেগুলো print করুন
for num in range (1,51):
    if num % 3 == 0 and num % 5 == 0:
        print(num)