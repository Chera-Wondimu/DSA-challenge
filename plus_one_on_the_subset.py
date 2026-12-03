t = int(input())
for _ in range(t):
  n = int(input())
  a = sorted(list(map(int, input().split())))
  print(a[-1]- a[0])