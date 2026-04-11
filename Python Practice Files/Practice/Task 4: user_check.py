# users থেকে duplicate remove করুন → (set use করে)
# প্রতিটা user check করুন:
# যদি blocked হয় → "Blocked: <user>"
# যদি active হয় → "Active: <user>"
# না হলে → "Inactive: <user>"

users = ["sakim", "rahim", "karim", "sakim", "asif"]
active_users = ("sakim", "asif")   # tuple (fixed)
blocked_users = {"rahim"}          # set

uni_user= set(users)

for x in uni_user:
    if  x in blocked_users:
        print("Blocked user:", x)
    elif x in active_users:
        print("active users:", x)
    else:
        print("inactive user:", x)        

       