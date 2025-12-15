# L2.E1
a = int(input("Enter angle 1: "))
b = int(input("Enter angle 2: "))
c = int(input("Enter angle 3: "))

if a+b+c == 180:
    if 90 in (a,b,c):
        print("Right angled")
    elif a >90 or b>90 or c > 90:
        print("Obtuse angled")
    else:
        print("Acute Angled")
else:
    print("Angles do not form a triangle")

# END L2.E1