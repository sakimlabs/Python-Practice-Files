# apps_list থেকে duplicate remove করুন (set ব্যবহার করে)
# প্রতিটা app check করুন:
# যদি favorite_apps এ থাকে → "Favorite app: <app>"
# না থাকলে → "Not favorite: <app>"

apps_list = ["facebook", "youtube", "facebook", "whatsapp", "instagram"]

favorite_apps = ("youtube", "instagram")

uni= set(apps_list)

for x in uni:
    if x in favorite_apps :
        print("Favorite app:",x)
    else:
        print("Not favourite:", x)    