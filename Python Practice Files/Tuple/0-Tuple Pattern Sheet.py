# 🔹 1. Create Tuple
t = (10, 20, 30)
print(t)

# 👉 single element tuple (important ⚠️)
t = (10,)
print(t)

# 🔹 2. Access Elements (Index)
t = (10, 20, 30)
print(t[0])   # first
print(t[-1])  # last


# 🔹 3. Slicing
t = (10, 20, 30, 40, 50)
print(t[0:3])   # (10, 20, 30)
print(t[:2])    # (10, 20)
print(t[2:])    # (30, 40, 50)


# 🔹 4. Loop Through Tuple
t = (10, 20, 30)
for i in t:
    print(i)


# 🔹 5. Length
t = (10, 20, 30)
print(len(t))


# 🔹 6. Check Value (in)
t = (10, 20, 30)
if 20 in t:
    print("Found")


# 🔹 7. Count & Index
t = (10, 20, 10, 30)
print(t.count(10))   # 2
print(t.index(20))   # position


# 🔹 8. Tuple is Immutable ⚠️
t = (10, 20, 30)
# t[0] = 100 ❌ ERROR


# 🔹 9. Convert Tuple ↔ List
t = (10, 20, 30)
l = list(t)
l.append(40)
t = tuple(l)
print(t)


# 🔹 10. Tuple Unpacking 🔥
t = (10, 20, 30)
a, b, c = t
print(a)
print(b)
print(c)


# 🔹 11. Nested Tuple
t = ((1, 2), (3, 4))
print(t[0])
print(t[1][1])