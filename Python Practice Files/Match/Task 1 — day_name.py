# একটা variable নিন day = 1
# match ব্যবহার করে print করবেন:
# 1 → Saturday
# 2 → Sunday
# 3 → Monday
# কিছু না মিললে → Invalid day
day = 1
match day:
    case 1:
        print("saturday")
    case 2:
        print("Sunday")  
    case 3:
        print("Monday")   
    case _:
        print("invalid day")       