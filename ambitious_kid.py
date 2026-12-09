from math import*
N = int(input())
A = list(map(int, input().split()))
ans = []
for i in range(N):
  ans.append(abs(A[i]))
print(min(ans))