capital_pais = {"Espanya": "Madrid", "França": "París", "Itàlia": "Roma"}
pais = input("introduce un pais: ").strip().title()
if pais in capital_pais.keys():
    print(f"la capital es {capital_pais[pais]}")
else:
    print("No tengo este pais")
print(capital_pais.get(pais, "no tengo este pais"))