entier = 42
flottant = 3.14
texte = "Python"
vrai_ou_faux = True

print(entier, "->", type(entier))
print(flottant, "->", type(flottant))
print(texte, "->", type(texte))
print(vrai_ou_faux, "->", type(vrai_ou_faux))
age_str = input("Quel âge as-tu ? ")
print("Tu as saisi :", age_str, "->", type(age_str))

age = int(age_str)
print("Après conversion :", age, "->", type(age))
age_str = input("Quel âge as-tu ? ")
print("Tu as saisi :", age_str, "->", type(age_str))

age = int(age_str)
print("Après conversion :", age, "->", type(age))
nombre = 10
print(nombre)

nombre = 10 + 5
print(nombre)
liste = [1, 2, 3]
print(liste)

liste.append(4)
print(liste)