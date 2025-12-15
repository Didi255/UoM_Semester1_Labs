sports = input()# obtaining input
SportList = sports.split() # split input by white space and inserting each sport to list
subjects = ["I", "We"]
verbs = ["play", "watch"]
for x in subjects: #selecting a subject
    for y in verbs: #selecting a verb
        for z in SportList: # selecting a sport
            print(f"{x} {y} {z}.") #obtaining sentence