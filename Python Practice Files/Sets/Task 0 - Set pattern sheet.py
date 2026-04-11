# 1. create set
colors = {"red", "blue", "green"}

# 2. print full set
print(colors)

# 3. duplicate auto remove
numbers = {1, 2, 2, 3, 3, 4}
print(numbers)

# 4. add one value
colors.add("yellow")

# 5. add multiple values
colors.update(["black", "white"])

# 6. remove value
colors.remove("red")

# 7. discard value
colors.discard("blue")

# 8. set length
print(len(colors))

# 9. value exists check
print("green" in colors)

# 10. loop through set
for item in colors:
    print(item)

# 11. clear set
colors.clear()

# 12. union
set1 = {1, 2, 3}
set2 = {3, 4, 5}
print(set1 | set2)

# 13. intersection
print(set1 & set2)

# 14. difference
print(set1 - set2)

# 15. symmetric difference
print(set1 ^ set2)