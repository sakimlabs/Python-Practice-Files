# duplicate remove করুন
# loop চালান
# যদি user blocked হয় → print "Blocked"
# যদি allowed হয় → print "Access Granted"
# না হলে → print "No Access"

users = ["sakim", "rahim", "karim", "sakim", "asif"]
allowed = ("sakim", "karim", "asif")
blocked = {"rahim"}
unique_user = set(users)
# print(unique_user)
for x in unique_user:
    if x in blocked:
        print("Blocked")
    elif x in allowed:
        print("Access Granted")
    else:
        print("No Access")    