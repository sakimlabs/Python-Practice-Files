# duplicate remove করুন
# প্রতিটা product check করুন:
# out of stock হলে → "Out of Stock: <product>"
# available হলে → "Available: <product>"
# না হলে → "Not Listed: <product>"
# 🔥 Extra (important):
# 👉 একটা new set বানাবেন:
# available_now = set()
# যদি product available হয় → এই set এ add করবেন
# 🧾 শেষে print:
# print("Available Now:", available_now)

products = ["laptop", "mouse", "keyboard", "mouse", "monitor"]
available_products = ("laptop", "keyboard", "monitor")
out_of_stock = {"mouse"}
