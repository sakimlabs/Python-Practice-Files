# একটি dictionary বানান student নামে
# এর ভিতরে আরেকটি dictionary থাকবে marks নামে
# marks এর ভিতরে থাকবে:
# "math" → 80
# "english" → 75
# শুধু "math" এর value print করবেন
student = {
    "name": "Sakim",
    "age": 24,
    "dept": "CSE",
    "marks": {
        "math": 80,
        "english": 75
    }
}
print(student["marks"]["math"])