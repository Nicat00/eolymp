n = int(input())
l = list(map(int, input().split()))
negatives = [x for x in l if x < 0]
if not negatives:
  print("NO")
else:
    print(len(negatives))
    print(*negatives[::-1])