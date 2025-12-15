# from cs1033_evaluator import evaluate_lab9

INPUT_FILE_NAME = input()
################################################################################
# Do not change anything above this line
################################################################################

# Enter your code here
# Use INPUT_FILE_NAME variable to read the file instead of 'contamination_analysis.txt'
import re
def decide_atomic_level(atom_data):# deciding the atomic level of the atom
    level = [] # a list to append the relevant level
    if atom_data.get("S",0) >= 1 and atom_data.get("O",0) >= 4 and atom_data.get("Na",0) >= 1:# check if conditions for level 1 are satisfied and append "Level 1" to list if yes
        level.append("Level_1")
        #reduce the number of atoms used for level 1 from the values of the dictionary before considering the next level
        atom_data["S"] = atom_data.get("S") - 1
        atom_data["O"] = atom_data.get("O") - 4
        atom_data["Na"] = atom_data.get("Na") - 1
    if atom_data.get("S",0) >= 1 and atom_data.get("O",0) >= 3 and atom_data.get("Mg",0) >= 1:# check if conditions for level 2 are satisfied and append "Level 2" to list if ye
        level.append("Level_2")
         #reduce the number of atoms used for level 2 from the values of the dictionary before considering the next level
        atom_data["S"] = atom_data.get("S") - 1
        atom_data["O"] = atom_data.get("O") - 3
        atom_data["Mg"] = atom_data.get("Mg") - 1
    if atom_data.get("O",0) >= 2 and atom_data.get("Cl",0) >= 3:# check if conditions for level 3 are satisfied and append "Level 3" to list if ye
        level.append("Level_3")
    if len(level) > 1: #check if more than 1 levels are in the level list
        level = ["Level_4"] # append level 4 to the list and delete other levels
    elif not level:# check if there are no levels in the level list
        level = ["Level_0"]# append level 0 to the list
    return level # return the level list

chemical_names = []# list to get chemical names in order
atomic_levels = []# list to get atomic levels in order

with open(INPUT_FILE_NAME) as my_file:
    for line in my_file:#go through each line in the file
        chemical_name, molecular_formula = line.split() # get chemical name and molecular formula separately by spliiting from the space
        atoms_list = molecular_formula.split("-")#get atom and number of atoms separately
        atom_and_counts = {}#a dictionary to get atom and number as key and value pairs
        for atom in atoms_list:#go through each atom in atom_list
            match = re.search(r'^(.*?)(\d+)$', atom)#search for digit and non digit strings in the molecular formula
            if match:
                atom_name = match.group(1)#store atom name
                atom_number = int(match.group(2))#store atom number
                atom_and_counts[atom_name] = atom_and_counts.get(atom_name, 0) + atom_number # append atom and atom number as keyvalue pairs to the dictionary
            else:
                atom_and_counts[atom] = atom_and_counts.get(atom, 0) + 1 # append 1 as value if only name is given
        atomic_level = decide_atomic_level(atom_and_counts)# decide the relevant atomic level by sending the created dictionary
        chemical_names.append(chemical_name)# append chemical name to chemical names list
        atomic_levels.append(atomic_level)# append atomic_level to atomic level list
#open 5 files as Level 0, Level 1, Level 2, Level 3, Level 4
with open("Level_0.txt","w")as Level_0,open("Level_1.txt","w") as Level_1,open("Level_2.txt","w") as Level_2,open("Level_3.txt","w") as Level_3,open("Level_4.txt","w") as Level_4:
    for index,atomic_level in enumerate(atomic_levels): # go through each level in atomic level list and get item and index separately
        #get chemical name from the chemical names list using the index and write each name in the relevant file
        if "Level_0" in atomic_level:
            Level_0.write(chemical_names[index] + "\n")
        elif "Level_1" in atomic_level:
            Level_1.write(chemical_names[index] + "\n")
        elif "Level_2" in atomic_level:
            Level_2.write(chemical_names[index] + "\n")
        elif "Level_3" in atomic_level:
            Level_3.write(chemical_names[index] + "\n")
        elif "Level_4" in atomic_level:
            Level_4.write(chemical_names[index] + "\n")
    
    
################################################################################
# Do not change anything below this line.
# evaluate_lab9()