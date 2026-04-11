# 1. normal value access
print(server["ip"])

# 2. list inside dictionary
print(student["skills"][1])

# 3. nested dictionary
print(user["contact"]["email"])

# 4. update value
server["status"] = "active"

# 5. add new key
server["ip"] = "10.0.0.5"

# 6. delete key
del server["ip"]

# 7. all keys
print(server.keys())

# 8. all values
print(server.values())

# 9. all items
print(server.items())

# 10. key exists check
print("ip" in server)

# 11. get method
print(server.get("ip"))