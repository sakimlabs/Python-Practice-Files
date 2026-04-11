# duplicate remove করুন
# loop চালান
# যদি user allowed হয় → "Login Success"
# না হলে → "Login Failed"
# 👉 শেষে count দেখান:
# total success
# total failed

users = ["sakim", "rahim", "karim", "asif", "rahim"]
allowed = {"sakim", "karim", "asif"}
total_success=0
total_failed=0
unique_user= set(users)
for i in unique_user:
    if i in allowed:
        print("Login success")
        total_success+=1
    else:
        print("Login failed")
        total_failed+=1
print(total_success)
print(total_failed)            