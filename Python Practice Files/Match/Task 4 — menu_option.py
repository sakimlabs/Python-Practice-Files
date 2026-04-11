# option = 3
# match ব্যবহার করে print করবেন:
# 1 → Add User
# 2 → Delete User
# 3 → Update User
# 4 → View User
# অন্য কিছু হলে → Invalid Option
option = 3
match option:
    case 1:
        print("add user")
    case 2 :
        print("delete user")
    case 3:
        print("update user")
    case 4:
        print("view user")
    case _:
        print ("invalid option")                