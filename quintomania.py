t = int(input())
for _ in range(t):
  n = int(input())
  a = list(map(int, input().split()))
  ans = "YES"
  for i in range(1, n):
    if abs(a[i-1]- a[i]) != 5 and abs(a[i-1]- a[i]) != 7:
       ans = "NO"
       break
  print(ans)