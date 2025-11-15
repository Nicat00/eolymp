a = input()
if a[0] == '-':
    b = int(a[1]) + int(a[-1])
else:
    b = int(a[0]) + int(a[-1])
print(b)