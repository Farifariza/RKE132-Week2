""" Kirjuta programm, mis küsib kasutajalt tema perekonnanime ja sugu (vali „m“ või „n“).
Programm tervitab kasutajat vastavalt soole:
Kui kasutaja valib „m“, väljasta: „Tere, härra [Perekonnanimi]!“
Kui kasutaja valib „n“, väljasta: „Tere, proua [Perekonnanimi]!“
Kui kasutaja sisestab midagi muud, väljasta: „Tere tulemast, [Perekonnanimi]! (sugu ei olegi tähtis).“
  """
#Algus
#Küsi kasutajalt ta perekonnanimi
#Salvesta vastus muutujasse perekonnanimi
#Küsi kasutajalt ta sugu "(m/n)"
#Salvesta vastus muutujasse gender
#Kui gender on võrdne "m", siis väljasta ekraanile:" Tere,härra {perekonnanimi}".
#Muidu kui gender on võrdne "n", siis väljasta ekraanile "Tere, proua {perekonnanimi}".
#Muidu (kui sisestus ei olnud õige), siis välja ekraanile: "Tere tulemast,", {perekonnanimi} + "! (sugu ei olegi tähtis),")
#Lõpp

perekonnanimi = input("Sisesta oma perekonnanimi:")
sugu = input("Sisesta oma sugu m/n:")
if sugu =="m" :
    print(f"Tere, härra {perekonnanimi}!")
elif sugu == "n" :
    print(f"Tere, proua {perekonnanimi}!")
else:
    print(f"Tere tulemast, {perekonnanimi}! (sugu ei olegi tähtis).")
