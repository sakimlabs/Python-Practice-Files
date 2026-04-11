# Requirement:
# একটি dictionary বানান student নামে
# "name"
# "age"
# get() ব্যবহার করে "dept" এর value বের করতে চেষ্টা করবেন
# যদি key না থাকে, তাহলে default value হিসেবে "Not Found" print করবেন
student= {
    "name": "Sakim",
    "age": 24,
    #"dept": "CSE"
}
x=student.get("dept", "Not Found")
print(x)