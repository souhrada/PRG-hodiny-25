import sqlite3

# vytvoření spojení s databází
connection = sqlite3.connect("game.db")

# vytvoření kurzoru, který nám umožňuje navigaci po databázi
cursor = connection.cursor()

# user_input_character = input("Přidej postavičku do databáze: ")
# user_input_class = input("Jakou má classu: ")
level = 1
gold = 0

# zápis do datábze

# cursor.execute("INSERT INTO characters (name, class, level, gold) VALUES (?, ?, ?, ?)", (user_input_character, user_input_class, level, gold))

# potvrzení vložení dat do db
connection.commit()


cursor.execute("SELECT * FROM characters")

# fetchall() získá data a umožní nám je uložit pod proměnnou
# data se vrací jako list jednotlivých řad (rows), data jsou v podobě tuple
# [(data řady 1, další data řady1), (data řady 2, další data řady 2)]
rows = cursor.fetchall()
for row in rows:
    print(row)

print(rows)
print(rows[3][1])

connection.close()
