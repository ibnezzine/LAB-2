# 🐍 README – Les types de données et les variables en Python

## 1. Présentation du TP

Ce TP permet de découvrir les principaux types de données en Python, la conversion des types, l'affectation des variables et la manipulation des listes.

## 2. Code source

```python
# Affichage des types de données
print(entier, "->", type(entier))
print(flottant, "->", type(flottant))
print(texte, "->", type(texte))
print(vrai_ou_faux, "->", type(vrai_ou_faux))

# Saisie et conversion de l'âge
age_str = input("Quel âge as-tu ? ")
print("Tu as saisi :", age_str, "->", type(age_str))

age = int(age_str)
print("Après conversion :", age, "->", type(age))

# Affectation et modification d'une variable
nombre = 10
print(nombre)

nombre = 10 + 5
print(nombre)

# Création et modification d'une liste
liste = [1, 2, 3]
print(liste)

liste.append(4)
print(liste)
```

## 3. Fonctionnement du programme

Le programme présente plusieurs opérations :

1. Afficher les valeurs et les types des variables.
2. Demander l'âge de l'utilisateur.
3. Observer que `input()` retourne une chaîne de caractères.
4. Convertir l'âge en entier avec `int()`.
5. Affecter une valeur à une variable.
6. Modifier la valeur d'une variable.
7. Créer une liste et ajouter un élément avec `append()`.

## 4. Notions Python utilisées

| Instruction | Rôle |
|---|---|
| `int` | Nombre entier |
| `float` | Nombre décimal |
| `str` | Chaîne de caractères |
| `bool` | Valeur True ou False |
|
