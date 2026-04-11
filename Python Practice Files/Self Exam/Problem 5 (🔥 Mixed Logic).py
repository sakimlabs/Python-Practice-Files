# duplicate remove করুন
# 👉 hint: set ব্যবহার করতে পারেন
# Step 2:
# 👉 loop চালান
# Step 3:
# 👉 condition check করুন:
# number > 25 → "High"
# না হলে → "Low"
# Step 4:
# 👉 count রাখুন:
# total High কয়টা
# total Low কয়টা

data = [10, 20, 10, 30, 40, 20, 50]
uni_data= set(data)
total_high=0
total_low=0
for num in uni_data:
    if num > 25:
        print("High")
        total_high+=1
    else:
        print("Low")
        total_low+=1    
print(total_high) 
print(total_low)       