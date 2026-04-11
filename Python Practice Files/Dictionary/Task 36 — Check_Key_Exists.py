# Requirement:
# একটি dictionary বানান server নামে
# Key থাকবে:
# "name" → "web01"
# "ip" → "10.0.0.10"
# "status" → "active"
# চেক করবেন "ip" key আছে কি না
# তারপর result print করবেন
server= {
    "name": "web01",
    "ip": "10.0.0.10",
    "status": "active"
}

print("ip" in server)