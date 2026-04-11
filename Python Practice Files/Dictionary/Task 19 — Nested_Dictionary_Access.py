# Requirement:
# একটি dictionary বানান employee নামে
# এর ভিতরে contact নামে আরেকটি dictionary থাকবে
# contact এর ভিতরে থাকবে:
# "email" → যেকোনো email
# "phone" → যেকোনো number
# শুধু "phone" print করবেন
employee= {
    "contact": {
        "email": "sakim@xyz.com",
        "phone": "0192234254"
            }
}
print(employee["contact"]["phone"])

