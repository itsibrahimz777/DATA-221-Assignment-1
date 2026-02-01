def power_function(x, y):
    return x ** y

pairs = [[5, 2], [3, -1], [4, 3], [2, 0]]

results = []

for x, y in pairs:   # argument unpacking
    if y < 0:
        continue     # skip negative exponents
    results.append(power_function(x, y))

print(results)