a = input()
i = 0
c = "AEIOUY"
for char in a:
    if char in c:
        i += 1
print(i)