# role = "editor"
# match ব্যবহার করে print করবেন:
# "admin" → Full access
# "editor" → Edit access
# "viewer" → View only
# অন্য কিছু হলে → No access
role= "editor"
match role:
    case "admin":
        print("full access")
    case "editor":
        print("edit access")
    case "viewer":
        print("view only")
    case _:
         print("no access")