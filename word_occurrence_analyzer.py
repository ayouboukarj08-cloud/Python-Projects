S = input("Donner une chaîne : ")

mots = S.split()
L = []

for mot in mots:
    indices = []
    for i in range(len(mots)):
        if mots[i] == mot:
            indices.append(i)
    t = (mot, len(indices), indices)
    if t not in L:
        L.append(t)
print(L)
n = 0
for t in L:
    n = n + t[1]
mots = [""] * n
for t in L:
    for i in t[2]:
        mots[i] = t[0]
S = " ".join(mots)
print(S)
etini db hada
