a = int(input("Enter a :"))
b = int(input("Enter b :"))
c = int(input("Enter c :"))

b2 = b * b

rt = (b2 - 4 *a * c) ** 0.5

A1 = (rt - b)/(2*a)
A2 = (-rt - b) / (2*a)

print(f"Roots are:  {A2} {A1}")