import os 
os.environ['MPLCONFIGDIR'] = os.getcwd() + "/configs/"
# from cs1033_evaluator import evaluate_lab9
import matplotlib.pyplot as plt

input_file_name = input()

# Your code should be included here. 
# Avoid using the print function in the code, as it may cause errors
with open(input_file_name) as my_file:# open file
    first_line = my_file.readline() # read the first line and store it in a variable
    second_line = my_file.readline() # read the second line and store it in a variable

v_in,v_out,tolerance = first_line.split(",") # obtaining v_in, v_out and tolerance by splitting the string by commas
#convert v_in,v_out into strings and tolerance into float
v_in = int(v_in)
v_out = int(v_out)
tolerance = float(tolerance)
# get all the resistance values to a list after converting them to integers
resistor_list = list(map(int,second_line.split(",")))
# print(resistor_list)
#obtaining the max and min voltage
max_voltage = v_out + tolerance
min_voltage = v_out -tolerance

def validating_output_voltage(v_input,r1,r2):# function to check if the output voltage for resistances is within the voltage range
    cal_v_out = v_input * (r2/(r1+r2)) # calculating output voltage
    return min_voltage <= cal_v_out <= max_voltage #check if in the range and giving outputs


def calculate_power_dissipation(v_input,r1,r2): #calculating the power dissipation for a given pair of resistors
    cal_power = (v_input ** 2)/(r1+r2)
    return cal_power

power_list = [] # list to store the powers of valid resistor pairs
resistor_pair_list = [] # list to store the relevant resistor pairs with respect to the powers

for index_1,r1 in enumerate(resistor_list): # get one resistor value from list
    for index_2,r2 in enumerate(resistor_list):# get another resistor from the list
        if index_1 == index_2: #ignore the pair if same resistor values taken
            continue
        validity = validating_output_voltage(v_in,r1,r2) # check if the r1 and r2 pair is a valid pair of resistors which can give output voltage within the given range
        if validity is True: # if a valid pair
            power = calculate_power_dissipation(v_in,r1,r2) # calculate the power dissipation
            power_list.append(power) # append power value to the power list
            resistor_pair = [r1,r2] # store the pair in a list
            resistor_pair_list.append(resistor_pair) # append the above list to the list of pairs
# print(power_list)
# print(resistor_pair_list)
minimum_power = min(power_list)# find the min power dissipation
min_index = power_list.index(minimum_power) # get the index which has the min power dissipation
min_resistor_pair = resistor_pair_list[min_index] # select the relevant pair that gave this power dissipation by index chosen above
line = ", ".join(str(resistor) for resistor in min_resistor_pair) # format the resistor pairs in order to write in the output file

with open("output.txt","w") as output_file: #open output file
    output_file.write(line)# write the formatted line in the output file
##getting values for the graph
new_r1 = min_resistor_pair[0]# get value for r1
new_r2 = min_resistor_pair[1]# get value for r2
#get values for resistance and voltage
v_new_values = []
load_resistor_values = []
for load_resistor in range(10,1001):
    mod_pair = (new_r2 * load_resistor)/(new_r2 + load_resistor)
    v_new = mod_pair / (new_r1 + mod_pair)
    load_resistor_values.append(load_resistor)
    v_new_values.append(v_new)
#plotting the graph
plt.plot(load_resistor_values, v_new_values , color='blue')
# Adding labels and title
plt.xlabel('Resistance(ohms)')
plt.ylabel('Voltage(V)')
plt.title('Voltage Vs Resistance')
plt.show()


#
#



################################################################################
# Please do not edit anything below this line.
# evaluate_lab9()

##################### End of the programme #####################################