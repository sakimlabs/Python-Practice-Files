# numbers = [5,10,15,20,25,30]

# List থেকে শুধু even number print করুন
numbers = [5,10,15,20,25,30]
even=0
for i in numbers:
    if i %2==0:
        even+=1
        print(i)