# Requirement:
# একটি dictionary বানান server নামে
# Key থাকবে:
# "name" → "web01"
# "ip" → "10.0.0.10"
# "status" → "active"
# for loop ব্যবহার করে key এবং value দুটোই print করবেন
server ={
    "name": "web01",
    "ip": "10.0.0.10",
    "status": "active"
}

for key, value in server.items():
    print(key, value)
