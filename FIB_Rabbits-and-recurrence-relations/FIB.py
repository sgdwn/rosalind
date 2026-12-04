
n_1 = 1
n_2 = 1

months = 36
k = 5
months = months - 2

for i in range(months):
  n = n_1 + k*n_2
  n_2 = n_1
  n_1 = n

print(n)
