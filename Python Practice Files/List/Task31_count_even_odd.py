# numbers = [10,15,20,25,30,35,40]

# List এ কয়টা even এবং কয়টা odd number আছে তা count করুন।

numbers = [10,15,20,25,30,35,40]
even=0
odd=0
for i in numbers:
    if i%2==0:
        even+=1
        
    else:
        odd+=1
print(even)
print(odd)               