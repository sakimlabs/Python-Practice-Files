# নতুন list বানান
# শুধু যেগুলো:
# even AND > 10
# 👉 সেগুলো রাখুন
numbers = [5, 12, 7, 18, 3, 20, 9]
even_10= []
for num in numbers:
    if num % 2 == 0 and num > 10:
        even_10.append(num)  ## eiline e () er poriborte [ ] decelam
print(even_10)