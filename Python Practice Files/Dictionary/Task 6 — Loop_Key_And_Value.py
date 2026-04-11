# Requirement:
# একটি dictionary বানান student নামে
# "name"
# "age"
# "dept"
# loop ব্যবহার করে key and value দুটোই print করবেন


student = {
    "name": "sakim",
    "age": 23,
    "dept": "CSE"
}

for key, value in student.items():
    print(key, ":", value)
