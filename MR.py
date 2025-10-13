def Miller(n, a):
    g = gcd(a, n)
    if n%2 == 0 or (1 < g < n):
        return "Composite"
    m = n - 1
    k = 0
    q = m
    while q % 2 == 0:
        q //= 2
        k+=1
        
    a = power_mod(a, q, n)
        
    if a == 1:
        return "Fail"
    for i in range(k):
        if a == n - 1:
            return "Fail"

        a = power_mod(a, 2, n)
        return "Composite"
        
    

Miller(561, 2)