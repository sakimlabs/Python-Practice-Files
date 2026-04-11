# Requirement:
# একটি tuple নিন:
# (10, 20, 30, 40)
# 📌 কাজ:
# 👉 আপনি tuple modify করতে পারবেন না ❌
# তাই:
# এটাকে list এ convert করুন
# 20 কে replace করে 200 করুন
# আবার tuple বানান
# final tuple print করুন
t = (10, 20, 30, 40)
a = list(t)
a[1] = 200 ## akhane vul korce
b = tuple(a)
print(b)