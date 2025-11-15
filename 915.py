a,b,c = input().split(" ")
a = int(a)
b = int(b)
c = int(c)
if a*a + b*b == c*c or b*b + c*c == a*a or a*a + c*c == b*b:
    print("YES")
else:
    print("NO")