a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

import math
lcm = abs(a*b) // math.gcd(a, b)

print("LCM is:", lcm)