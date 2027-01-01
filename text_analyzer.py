S = input("Donner un texte : ")
c = 0
p = 0
for i in S:
    if i != " ":
        c = c + 1
    if i == "." or i == "!" or i == "?":
        p = p + 1
m = len(S.split())
print("Nombre de caractères :", c)
print("Nombre de mots :", m)
print("Nombre de phrases :", p)
