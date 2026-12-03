import math

x = float(input("Ведіть значення х="))

if x>=1:
    y=x*math.exp(x)
else:
    y=(1-x)**0.5
print(f"y = {y:.4f}")
