# user থেকে input নিবেন (1, 2, 3)
# তারপর:
# Input	Output
# 1	Start Server
# 2	Stop Server
# 3	Restart Server
# অন্য কিছু	Invalid
server = int(input("enter any number "))
match server:
    case 1:
        print("Start Server")
    case 2 :
        print("Stop Server")
    case 3 :
        print("Restart Server")
    case _: ## akhane bule gacelam
        print("invalidid")    
