# Requirement:
# একটি dictionary বানান app নামে
# Key থাকবে:
# "name" → "nginx"
# "port" → 80
# "status" → "running"
# get() ব্যবহার করে শুধু "status" print করবেন
app={
    "name": "ngnix",
    "port": "80",
    "status": "running"
}
print(app.get("status"))