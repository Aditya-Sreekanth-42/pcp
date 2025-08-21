def gcd(a, b):
    Snt = 0
    while b != 0:
        a, b = b, a % b
        Snt += 1
    return a, Snt

num1 = 10**9
num2 = num1 + 1
result = gcd(num1, num2)

print(f"The GCD of {num1} and {num2} is: {result}")
