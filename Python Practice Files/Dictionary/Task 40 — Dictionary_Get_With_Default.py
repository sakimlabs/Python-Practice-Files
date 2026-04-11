# Requirement:
# একটি dictionary বানান service নামে
# Key থাকবে:
# "name" → "docker"
# "port" → 2375
# get() ব্যবহার করে "status" print করবেন
# যদি key না থাকে, তাহলে "not found" দেখাবেন
service={
    "name": "docker",
    "port": 2375
}

print(service.get("status", "not found"))
    