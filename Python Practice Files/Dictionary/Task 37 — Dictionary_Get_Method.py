# Requirement:
# একটি dictionary বানান server নামে
# Key থাকবে:
# "name" → "web01"
# "ip" → "10.0.0.10"
# "status" → "active"
# get() ব্যবহার করে শুধু "ip" print করবেন
server = {
    "name": "web01",
    "ip": "10.0.0.10",
    "status": "active"
}
print(server.get("ip"))