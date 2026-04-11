# duplicate remove করুন
# check করুন:
# blocked হলে → "Blocked: <email>"
# verified হলে → "Verified: <email>"
# না হলে → "Unverified: <email>"

emails = ["a@gmail.com", "b@gmail.com", "a@gmail.com", "c@gmail.com"]
verified_emails = ("a@gmail.com",)
blocked_emails = {"c@gmail.com"}

vaild_emails= set(emails)
for i in vaild_emails:
    if i in blocked_emails:
        print("blocked",i)
    elif i in verified_emails:
        print("verified:", i)
    else:
        print("unverified:", i)        