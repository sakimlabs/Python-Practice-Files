# Requirement:
# একটি dictionary বানান service নামে
# Key থাকবে:
# "name" → "docker"
# "status" → "stopped"
# তারপর "status" এর value "running" করে update করবেন
# শেষে পুরো dictionary print করবেন
service = {
    "name": "docker",
    "status": "stopped"
}
service["status"]="running"
print(service)