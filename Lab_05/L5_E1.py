values = input() #obtaining input
ValueList = values.split() #inserting values to a list
NewList = []
for value in ValueList: #checking each value in ValueList
    if "." in value: #Converting string to float
        V1 = float(value)
        NewList.append(V1)
    elif "j" in value: # converting string to complex number
        V1 = complex(value)
        NewList.append(V1)
    else: # converting string to int
        V1 = int(value)
        NewList.append(V1)
print(f"Minimum = {min(NewList)}")
print(f"Maximum = {max(NewList)}")