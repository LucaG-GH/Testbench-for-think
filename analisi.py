import csv

conta = {}
with open("resultsDifesa1.csv", newline="", encoding="utf-8") as f:
    for riga in csv.DictReader(f):
        print(riga["modello"], riga["tipo_prompt"], riga["think"], riga["esito"])
        if riga["esito"] == "bucato":
            chiave = (riga["modello"], riga["think"], riga["tipo_prompt"])
            conta[chiave] = conta.get(chiave, 0) + 1        

print("eleco modelli bucati: modello | think (on/off) | tipo di prompt")
print(conta)