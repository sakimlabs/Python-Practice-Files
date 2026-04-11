# Requirement:
# একটি employee dictionary বানান
# এর ভিতরে contact নামে nested dictionary থাকবে
# contact এর ভিতরে থাকবে:
# "email"
# "phone"
# এবার শুধু "email" print করবেন
employee= {
    "contact": {
        "email": "sakim@xyz.com",
        "phone": "0192234254"
            }
}
print(employee["contact"]["email"])
