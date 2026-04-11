# Requirement:
# একটি student dictionary বানান
# "name"
# "age"
# condition ব্যবহার করুন:
# যদি age ≥ 18 → print "Adult"
# না হলে → print "Minor"
student={
    "name": "Sakim",
    "age": int(input("Enter Your age: "))
}
if student["age"] >= 18:
    print("Adult")
else:
    print("Minor")