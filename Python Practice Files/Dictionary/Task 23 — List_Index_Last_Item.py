# Requirement:
# একটি dictionary বানান server নামে
# Key থাকবে:
# "name" → "App Server"
# "services" → ["Nginx", "Gunicorn", "Redis"]
# শুধু "Redis" print করবেন
server = {
    "name": "App Server",
    "services": ["Nginx", "Gunicorn", "Redis"]
}
print(server["services"][2])