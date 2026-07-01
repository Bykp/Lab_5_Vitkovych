n = int(input())
MOD = 12345

if n == 1:
    print(2 % MOD)
elif n == 2:
    print(4 % MOD)
elif n == 3:
    print(7 % MOD)
else:
    a, b, c = 2, 4, 7
    for _ in range(4, n + 1):
        a, b, c = b, c, (a + b + c) % MOD
    print(c)
