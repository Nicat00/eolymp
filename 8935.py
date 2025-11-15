a,b = input().split()
a = int(a)
b = int(b)
c = ""
for i in range(a, b + 1):
    if i % 2 == 1:
        c += str(i)
        c += " "
print(c)
