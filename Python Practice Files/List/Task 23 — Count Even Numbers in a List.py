# numbers = [10,15,20,25,30,35,40]

# list এ কতগুলো even number আছে সেটা print করুন।

numbers = [10,15,20,25,30,35,40]
count=0
for i in numbers:
    if i %2 ==0:
        count+=1
print(count)        
