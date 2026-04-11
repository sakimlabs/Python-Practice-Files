# Requirement:
# একটি tuple নিন:
# (10, 20, 30, 40)
# 📌 কাজ:
# loop ব্যবহার করে সব element print করুন
# loop ব্যবহার করে সব element এর sum বের করুন
num = (10, 20, 30, 40)
total=0
for i in num:
    print(i)
    total+=i
print("total sum:", total)