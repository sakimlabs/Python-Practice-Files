# Requirement:
# একটি dictionary বানান user নামে
# Key থাকবে:
# "name" → "Sakim"
# "email" → "sakim@gmail.com"
# "role" → "admin"
# তারপর "email" key delete করবেন
# শেষে পুরো dictionary print করবেন
user ={
    "name": "Sakim",
    "email": "sakim@gmail.com",
    "role": "admin"
}
del user["email"]
print(user)