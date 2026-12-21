from math import*
a , b = map(int, input().split())
if a == b:
  print(a)
if a < b :
  print(gcd(a, a+1, b))
