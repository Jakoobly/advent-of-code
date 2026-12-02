with open("input.txt", "r", encoding="utf-8") as datei:
    zeilen = [zeile.strip() for zeile in datei]

dictionary = {}

for zahl in zeilen:
    if zahl in dictionary:
        dictionary[zahl] += 1
    else:
        dictionary[zahl] = 1

print(dictionary)



top_3 = sorted(dictionary.items(), key=lambda x: x[1], reverse=False)[:3]

print("Top 3 häufigsten Zahlen:", top_3)

ergebnis = 1
for zahl, _ in top_3:
    ergebnis *= int(zahl)


print("Produkt der drei häufigsten Zahlen:", ergebnis)