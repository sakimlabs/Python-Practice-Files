
# Tuple:
# (10, 20, 10, 30, 10, 40)
# 🎯 কাজ:
# কতবার 10 আছে → count
# 30 এর index print
# 50 check:
# থাকলে → index
# না থাকলে → "Not Found"
num = (10, 20, 10, 30, 10, 40)
total = 0
for i in num:
    if i == 10:
        total +=1
print("total 10:", total)
print(num.index (30))
if 50 in num:
    print(num.index (50))
else:
    print("not found")    
