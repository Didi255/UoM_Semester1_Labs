x = 0
AllMarks = []
while x< 4:# obtaining marks of four students
    StudentMarks = []
    marks = input()
    L1 =  marks.split() # split input by white space and inserting each mark to list
    for values in L1:
        StudentMarks.append(int(values)) # converting string marks into ints and adding them to a list per each student
    AllMarks.append(StudentMarks) # adding lists of each student into a common list
    x = x + 1
for row in AllMarks:# calculating total and average for each student
    total = sum(row)
    print(f"Total: {total} Average: {round(total/3,1)}")