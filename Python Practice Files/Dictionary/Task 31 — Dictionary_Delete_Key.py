# Requirement:
# একটি dictionary বানান server নামে
# Key থাকবে:
# "name" → "web01"
# "ip" → "10.0.0.10"
# "status" → "active"
# তারপর "ip" key delete করবেন
# শেষে পুরো dictionary print করবেন
server= {
    "name": "web01",
    "ip": "10.0.0.10",
    "status": "active"
}
del server["ip"]
print(server)