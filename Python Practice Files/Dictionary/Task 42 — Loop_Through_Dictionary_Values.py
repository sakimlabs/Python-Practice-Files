# Requirement:
# একটি dictionary বানান server নামে
# Key থাকবে:
# "name" → "web01"
# "ip" → "10.0.0.10"
# "status" → "active"
# for loop ব্যবহার করে শুধু all values print করবেন
server ={
    "name": "web01",
    "ip": "10.0.0.10",
    "status": "active"
}
for i in server.values():
    print(i)