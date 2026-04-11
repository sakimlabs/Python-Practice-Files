# Requirement:
# একটি dictionary বানান project নামে
# Key থাকবে:
# "name" → "DevOps Setup"
# "team" → {"members": ["Sakim", "Rahim", "Karim"]}
# শুধু "Rahim" print করবেন
project= {
    "name": "Devops Setup",
    "team": {
        "members": ["Sakim", "Rahim", "karim"]
    }
}
print(project["team"]["members"][1])