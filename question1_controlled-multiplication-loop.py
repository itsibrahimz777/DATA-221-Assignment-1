threshold = int(input("Threshold: "))

product = 1

currentNumber = 1

while product <= threshold:
    product *= currentNumber
    currentNumber += 1


print(f" Product: {product}, Integer that caused the product to exceed the threshold: {currentNumber}" )

