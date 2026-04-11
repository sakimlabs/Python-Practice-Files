numbers = [12, 45, 7, 89, 23, 67, 34, 90, 54]
largest = numbers[0]
second = numbers[0]

for num in numbers:
    if num > numbers:
        second = largest
        largest = num
    elif num > second and num !=  second:
        second = num
print (second)