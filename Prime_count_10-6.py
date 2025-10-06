prime_count = 0 
MAX = 100
densities = []
for k in range(MAX):
    if ZZ(k).is_prime():
        prime_count += 1
        densities.append([k, prime_count/k])
list_plot(densities) + plot(1/ln(x), (x, 1, MAX), color = 'black')

# RR is for formatting, makes the number readable
RR(2^512/ln(2^512) - (2^511/ln(2^511)))