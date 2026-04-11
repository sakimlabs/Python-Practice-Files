# even number আলাদা list-এ রাখুন
# odd number আলাদা list-এ রাখুন
# শেষে print করুন
numbers = [10, 15, 20, 25, 30, 35]
even=[]
odd=[]

for num in numbers:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)
print(even)
print(odd)        