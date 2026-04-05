def ans(N, A, B):
    MOD = 10**9 + 7

    A.sort(reverse=True)
    B.sort()  # important: 0-blocks ascending

    # CASE 1: start with 1
    res1 = 0
    i = j = 0
    for k in range(2 * N):
        if k % 2 == 0:  # 1-block
            p = pow(2, A[i], MOD)
            res1 = (res1 * p + (p - 1)) % MOD
            i += 1
        else:  # 0-block
            res1 = (res1 * pow(2, B[j], MOD)) % MOD
            j += 1

    # CASE 2: start with 0
    res2 = 0
    i = j = 0
    for k in range(2 * N):
        if k % 2 == 0:  # 0-block
            res2 = (res2 * pow(2, B[j], MOD)) % MOD
            j += 1
        else:  # 1-block
            p = pow(2, A[i], MOD)
            res2 = (res2 * p + (p - 1)) % MOD
            i += 1

    return max(res1, res2)


A = int(input("enter a"))
B = int(input("enter b"))
N = int(input("enter n"))

print(ans(N,A,B))