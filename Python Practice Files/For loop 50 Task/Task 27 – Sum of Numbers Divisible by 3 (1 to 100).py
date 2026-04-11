#Task 27 – Sum of Numbers Divisible by 3 (1 to 100)
total= 0
for num in range (1,101):
    if num % 3 ==0:
        total+=num
print(total)        