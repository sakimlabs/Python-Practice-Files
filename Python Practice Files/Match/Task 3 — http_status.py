# status = 404
# match ব্যবহার করে print করবেন:
# 200 → OK
# 404 → Not Found
# 500 → Server Error
# অন্য কিছু হলে → Unknown Status
status = 200
match status:
    case 200:
        print("ok")
    case 404:
        print("Not found")
    case 500:
        print("server error")
    case _:
        print("unknown status")            