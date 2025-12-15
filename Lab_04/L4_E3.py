msg = input("Enter message: ") #obtaining message 
base = int(input("Enter base: ")) # obtaining base value
cod = ""
for ch in msg:
    st = ""
    a = ord(ch) #obtaining ascii value for each character
# obtaining ascii value for each character to the base 4
    while a>0:
        rem = str(a % base)
        a //= base
        st = rem + st
    cod += st # combining to the base value of each character
print(cod)