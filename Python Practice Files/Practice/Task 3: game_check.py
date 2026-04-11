# games থেকে duplicate remove করুন (set ব্যবহার করে)
# প্রতিটা game check করুন:
# যদি favorite হয় → "Favorite game: <game>"
# না হলে → "Not favorite: <game>"

games = ["pubg", "freefire", "pubg", "cod"]

favorite_games = ("pubg",)
unk_game= set(games)

for x in unk_game:
    if x in favorite_games:
        print("Favorite game:",x)
    else:
        print("not favourit:", x)    