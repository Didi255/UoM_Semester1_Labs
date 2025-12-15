import os 
os.environ['MPLCONFIGDIR'] = os.getcwd() + "/configs/"
import matplotlib.pyplot as plt
# from cs1033_evaluator import evaluate_lab7

MODEL_1_INPUT_FILE, MODEL_2_INPUT_FILE, MODEL_3_INPUT_FILE = input().split()
################################################################################
# Please do not edit anything above this line.


# Function to read a file and return speed list.
def get_speed(file_name):
    speed = []
################## YOUR CODE STARTS HERE. ######################################
# Read the file and get the values into the list.
    with open(file_name) as my_file:# open file and name it as my file
        for line in my_file:# go through each line in my file
            all_list = list(map(int,line.strip().split()))# get time and speed from each line by splitting it from the space
            speed.append(all_list[1])#append speed of the line to a list
################## YOUR CODE ENDS HERE. ########################################     
    return speed #return list of speeds from the file


# Function gets the filename and returns the speeds in metres per second format.
def convert_kmph_to_ms(filename):
################## YOUR CODE STARTS HERE. ######################################
# Read the values using get_speed function and return the converted values as a list.
    new_speed_list = []# a list to obtain the converted speeds
    speed_list = get_speed(filename) # call function and get the list of speeds
    for speed in speed_list: # go through each value in the speed list
        new_speed = speed * (5/18) # covert into ms-1
        rounded_new_speed = round(new_speed,4)# round off to nearest 4 decimal places
        new_speed_list.append(rounded_new_speed)# appended the final rounded value in ms-1 to a list
    return new_speed_list # return the list of speeds given in ms-1
   
################## YOUR CODE ENDS HERE. ########################################


# Function gets the speeds as a list of integers in metres per second format and returns the acceleration.
def get_acceleration(speeds):
    #Acceleration list is initialized to zero.
    #i.e. acceleration at time=0 is zero.
    acceleration = [0]
################## YOUR CODE STARTS HERE. ######################################
    #Write the code to calculate the acceleration. 
    times =[0]# list to get times 
    number_of_speeds = len(speeds)# get the number of speeds in the list
    for time in range(1,number_of_speeds):# get time in the range of number of speeds
        calculated_acc = (speeds[time]-speeds[time-1])/0.1 # calculating the acceleration
        rounded_acc = round(calculated_acc,2) # round off the acceleration into nearest 2 decimal places
        acceleration.append(rounded_acc)# append acceleration in to the list of accelerations
        
################## YOUR CODE ENDS HERE. ########################################
    return acceleration


######## WRITE THE CODE FOR TASK 1.4 and 1.5 BELOW #############################

        # Use MODEL_1_INPUT_FILE, MODEL_2_INPUT_FILE, MODEL_3_INPUT_FILE variable 
        # names instead of 'model1.txt', 'model2.txt', 'model3.txt' to read files
#obtaining a list of times
speed_count = len(get_speed(MODEL_1_INPUT_FILE))# get the length of the list of speeds
time = [] 
for time_value in range(speed_count):
    time.append(time_value)

accelerations_1 = get_acceleration(convert_kmph_to_ms(MODEL_1_INPUT_FILE))#get acceleration of the first list
accelerations_2 = get_acceleration(convert_kmph_to_ms(MODEL_2_INPUT_FILE))#get acceleration of the second list
accelerations_3 = get_acceleration(convert_kmph_to_ms(MODEL_3_INPUT_FILE))#get acceleration of the third list


with open("max_acceleration.txt","w") as acc_file:# open file to obtain maximum accelerations of each list
#obtaining maximum acceleration of each list and write it in the file
    acc_file.write(f"model1 {str(max(accelerations_1))}\n")
    acc_file.write(f"model2 {str(max(accelerations_2))}\n")
    acc_file.write(f"model3 {str(max(accelerations_3))}\n")

#appending all the acceleration lists to a list to obtain the graphs
model_acceleration =[]
model_acceleration.append(accelerations_1)
model_acceleration.append(accelerations_2)
model_acceleration.append(accelerations_3)

# Plotting the lines with different styles
plt.plot(time, model_acceleration[0] , label='model_1', color='green')
plt.plot(time, model_acceleration[1] , label='model_2', color='blue')  
plt.plot(time, model_acceleration[2] , label='model_3', color='orange')  
        
# Adding labels and title
plt.xlabel('Time(s)')
plt.ylabel('Acceleration(ms-2)')
plt.title('Acceleration Vs Time')
plt.show()

################################################################################
# Please do not edit anything below this line.
# evaluate_lab7()

##################### End of the programme #####################################