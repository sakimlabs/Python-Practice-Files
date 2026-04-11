# duplicate remove করুন
# প্রতিটা user check করুন:
# blocked হলে → "Access Denied (Blocked): <user>"
# allowed হলে → "Access Granted: <user>"
# না হলে → "Access Denied (Not Allowed): <user>"
# 🔥 Extra (important):
# count রাখবেন:
# কতজন allowed
# কতজন blocked
# কতজন not allowed
# শেষে print করুন:
# print("Allowed:", allowed_count)
# print("Blocked:", blocked_count)
# print("Not Allowed:", not_allowed_count)

login_attempts = ["sakim", "rahim", "karim", "sakim", "asif", "rahim"]
allowed_users = ("sakim", "karim", "asif")
blocked_users = {"rahim"}
valid_user= set(login_attempts)
# counts
allowed_count=0
blocked_count=0
not_allowed_count=0
# print(valid_user)
for i in valid_user:
    if i in blocked_users:
        blocked_count += 1
        print("Access Denied (Blocked):", i)
   
    elif i in allowed_users:
        allowed_count += 1
        print("Access Granted:", i)
    else:
        print("Access Denied (Not Allowed):", i)
        not_allowed_count+=1        
print("Allowed:",allowed_count)   
print("Blocked:", blocked_count)  
print("Not Allowed:", not_allowed_count)   
        