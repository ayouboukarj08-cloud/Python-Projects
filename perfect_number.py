n = int(input("Donner n : "))
s = 0
for i in range(1, n):
    if n % i == 0:
        s = s + i
if n > 1 and s == n:
    print(True)
else:
    print(False)
