# Requirement:
# একটি dictionary বানান server নামে
# Key থাকবে:
# "name" → "db01"
# "status" → "active"
# তারপর নতুন একটি key add করবেন:
# "ip" → "10.0.0.5"
# শেষে পুরো dictionary print করবেন
server = {
    "name": "db01",
    "status": "active",
}
server["ip"]= "10.0.0.5"
print(server)
