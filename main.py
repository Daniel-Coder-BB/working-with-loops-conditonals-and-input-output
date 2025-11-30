
opnieuw = True
while opnieuw:
    # vraag aantal uren dat auto geparkeerd staat
    uren_geparkeerd = int(input("Hoeveel uren sta je geparkeerd? "))
    # controleer of aantal uren geldig
    if uren_geparkeerd < 0:
        print("Is geen geldig aantal uren")
        continue
    # als uren groter dan 24 dan zeg maximum
    elif uren_geparkeerd > 24:
        print("Maximum 24 uur parkeren")
        continue
    # eerste uur 3 euro, elk extra uur +2uur
    prijs = 0
    if uren_geparkeerd == 1:
        prijs += 3
    elif uren_geparkeerd > 1:
        prijs += 3 + 2 * (uren_geparkeerd - 1)
    print(f"Je moet {prijs} euro betalen")
    #vragen als je opnieuw wilt berekenen
    vraag = input("Wil je opnieuw berekenen? (ja/nee)")
    if vraag.lower() == "nee":
        opnieuw = False
