# একটি tuple নিন:
# (10, 20, 30)
# 📌 কাজ:
# চেষ্টা করুন:
# t[0] = 100
# কি error আসে তা দেখুন
# তারপর fix করুন:
num = (10, 20, 30)
x = list(num)
x.append(100)
z= tuple(x)

print(z)