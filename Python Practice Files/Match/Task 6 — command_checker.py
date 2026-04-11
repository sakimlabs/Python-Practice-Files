# command = "restart"
# match ব্যবহার করে print করবেন:
# "start" → System starting
# "stop" → System stopping
# "restart" → System restarting
# "status" → System status check
# অন্য কিছু হলে → Invalid command
command= "restart"
match command:
    case "start":
        print("System Starting")
    case "stop":
        print("System Stoping")
    case "restart":
        print("System restarting")
    case "Status":
        print("System Status Check")
    case _:
        print("invalid command")                