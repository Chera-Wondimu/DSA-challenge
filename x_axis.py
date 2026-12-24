t = int(input())
for _ in range(t):
  x1, x2, x3 = map(int, input().split())
  mn = min(x1,x2,x3)
  mx = max(x1,x2,x3)
  print(mx-mn)