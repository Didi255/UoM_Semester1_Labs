from datetime import datetime
# from cs1033_evaluator import evaluate_L6_E2

def days_to_birthday(date):
    '''
    Calculates the number of days that have passed since the 1st of January 
    to the given date.

    :param date: A date string in the format of yyyy-mm-dd
    :return: The number of days to the date from 1st of January 
             (eg: date->2021-01-01, return->1)
    '''

    # Convert the date string to a datetime object
    datetime_object = datetime.strptime(date, "%Y-%m-%d")

    # Extract only the date and remove the timestamp
    date = datetime_object.date()

    # Find the number of days since the begining of the year
    num_days = date.timetuple().tm_yday

    return num_days


# Please do not edit anything above this line.
################################################################################


# Your code should be included here. 
# You may use the days_to_birthday(date) function in your solution.
file_name = input()# taking the input file name
# open the input and output files
with open(file_name) as myfile, open("output.txt", "w") as output_file: 
    count = 0 # assigning a variable to obtain the order of submission
    years = [] # obtaining a list of years according to submissions
    for line in myfile:
        name,birthday,gender =line.split()# separately obtaining the name, birthday and gender separately
        year, month, date = birthday.split("-") # obtaining the year, month and date separately from the birthday
        number_of_days = days_to_birthday(birthday) # obtainig the number of days to the birthday
        years.append(year) # appendinfg the year to the years list
        if gender == "F": # checking if the gender is female
            number_of_days += 500 # adding 500 to the number of days if the gender is female
        
        count = years.count(year) # obtaining the count of submission according to the relevant year
        # obtaining the number of days and count and formatting them to suit the length of the id number
        if number_of_days<10: 
            number_of_days = "00" + str(number_of_days)
        elif number_of_days < 100:
            number_of_days = "0" + str(number_of_days)
        if count < 10:
            count = "00" + str(count)
        elif count< 100:
            count = "0" + str(count)
        final = f"{name} {year}{number_of_days}{count}\n" # creating and assigning the id number according to the name
        output_file.write(final) # writing the assigned name and id number(line) in the output file
        


################################################################################
# Please do not edit anything below this line.
# evaluate_L6_E2()

##################### End of the programme #####################################