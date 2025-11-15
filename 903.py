n = input()
if n[0] > n[-1]:
    print(n[0])
elif n[0] == n[-1]:
    print("=")
else:
    print(n[-1])