# from cs1033_evaluator import evaluate_lab8
# Please do not edit anything above this line.
################################################################################


# Your code should be included here. 
# You should define and use the analyseSeriesCircuit(), analyseParallelCircuit() functions in your solution.
import math #import math module 
file_name = input() # take file name as input
def analyseSeriesCircuit(r,l,c,v,f): # calculating angular freaquancy, capacitor impedance,inductor impedance, total impedance,current,angle by giving  resistance , inductance , capacitance,voltage and freaquancy for a circuit in series
    angular_frequancy = 2*math.pi*f
    inductor_impedance = angular_frequancy*l
    capacitor_impedance = 1/(angular_frequancy*c)
    z_total = ((r**2)+(inductor_impedance-capacitor_impedance)**2)**0.5
    current = v/z_total
    angle_in_radians = math.atan((inductor_impedance-capacitor_impedance)/r) # getting inverse tan value for angle in radians
    final_angle = math.degrees(angle_in_radians)#calculating the angle in degrees
    return inductor_impedance,capacitor_impedance,z_total,current,final_angle
    
def analyseParallelCircuit(r,l,c,v,f): # calculating angular freaquancy, capacitor impedance,inductor impedance, total impedance,current,angle by giving  resistance , inductance , capacitance,voltage and freaquancy for a circuit in parallel
    angular_frequancy = 2*math.pi*f
    inductor_impedance = angular_frequancy*l
    capacitor_impedance = 1/(angular_frequancy*c)
    inverse_inductor_impedance = 1/inductor_impedance
    inverse_capacitor_impedance = 1/capacitor_impedance
    impedence_difference = (inverse_inductor_impedance - inverse_capacitor_impedance)
    inverse_r = 1/(r)
    inverse_z_total = (inverse_r**2 +impedence_difference**2)**0.5
    z_total = 1/inverse_z_total
    current = v/z_total
    angle_in_radians = math.atan(((1/inductor_impedance)-(1/capacitor_impedance))*r)
    final_angle = math.degrees(angle_in_radians)
    return inductor_impedance,capacitor_impedance,z_total,current,final_angle
    
with open(file_name) as my_file,open("result.txt","w") as output_file: # opening input and output files
    for line in my_file: # go through each line in input file
        Type,r,l,c,v,f = line.split() # split and get the different parameters
        #converting values to integers
        r = int(r)
        l = int(l)*(10**(-3))
        c = int(c)*(10**(-6))
        v = int(v)
        f = int(f)
        # calling the function based on its type
        if Type == "series": 
            inductor_impedance,capacitor_impedance,z_total,current,phase_angle = analyseSeriesCircuit(r,l,c,v,f)
        elif Type == "parallel":
            inductor_impedance,capacitor_impedance,z_total,current,phase_angle = analyseParallelCircuit(r,l,c,v,f)
        # creating the line to write in the iutput file based on the values obtained by calling the function
        line = f"{round(inductor_impedance,1)} {round(capacitor_impedance,1)} {round(z_total,1)} {round(current,1)} {round(phase_angle,1)}\n"
        # writing the created line in the file
        output_file.write(line)
output_file.close()# closing the  output file
################################################################################
# Please do not edit anything below this line.
# evaluate_lab8()

##################### End of the programme #####################################