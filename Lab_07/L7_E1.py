file_name = input()#taking file name as input
def calculating_d_max(p,l,e,i):# definition for calculating the maximum deflection
    d_max = p * (l **3)/(48*e*i)
    return d_max
def calculating_s_max(p,l,i):#definition for calculating the maximum bending stress
    s_max = (p*l)/(4*i)
    return s_max
with open(file_name)as my_file: #open file named as the input 
    line_number = 0
    for line in my_file:#go through each line in the file
        line_number += 1 #add 1 to line number
        l,e,i,p = map(float,line.split()) #obtainig the length,youngs modulus,moment of inertia and load from a given line
        e = e*(10**9)#convert young's modulud to standard units
        p = p*(10**3)#convert load into standard units
        dmax = calculating_d_max(p,l,e,i)# calling function to calculate maximum deflection and storing the returning value
        smax = calculating_s_max(p,l,i) #calling function to calculate maximum bending stress and storing the returning value
        print(f"Beam {line_number}: Length: {l} m, Max Deflection: {dmax:.6f} m, Max Bending Stress: {smax:.2f} Pa")#print the beam number, length, Max Deflection,Max Bending Stress of a given line
    
    