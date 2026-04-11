# grade = "A"
# match ব্যবহার করে print করবেন:
# "A" → Excellent
# "B" → Good
# "C" → Average
# "D" → Poor
# অন্য কিছু হলে → Fail
grade = "A"
match grade:
    case "A":
        print("Excellent")
    case "B":
        print("Good")  
    case "C":
        print("Average")
    case "D":
        print("poor")
    case _:
        print("fail")              