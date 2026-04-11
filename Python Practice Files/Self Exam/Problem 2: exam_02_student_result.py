# loop চালাতে হবে dictionary এর উপর
# 👉 প্রতিটা student এর জন্য check করবেন:
# Rules:
# marks ≥ 80 → "A+"
# marks ≥ 60 → "A"
# marks ≥ 50 → "B"
# না হলে → "Fail"
students = {
    "sakim": 75,
    "rahim": 40,
    "karim": 90,
    "asif": 55
}
for i in students.items():
    if i >= 80:
        print(key, "A+")
