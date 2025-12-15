x = True
row1 = input()
matrix = []
if row1 == "-1":
    x = False
else: #append values inserted, to a list by converting it to int values
    row = []
    StringList = row1.split()
    for values in StringList:
        row.append(int(values))
    matrix.append(row)
    length = len(row)  # Get the number of elements in the first row
while x:
    rowInput = input()
    if rowInput == "-1":
        break  # Exit the loop when input is "-1"
    StringList = rowInput.split()
    if len(StringList) != length:
        print("Invalid Matrix")
        x = False
        break
    try:
        row = list(map(int, StringList))  # Convert input to integers
        matrix.append(row)
    except ValueError:  # if non integer values inserted printing error
        print("Error")
        x = False
        break
# printing the transposee if the input is valid
if x is True:
    TransposeMatrix = [[matrix[row][col] for row in range(len(matrix))] for col in range(length)]
    for row in TransposeMatrix:
        print(" ".join(map(str, row)))