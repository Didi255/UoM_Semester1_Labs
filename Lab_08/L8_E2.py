INPUT_FILE_NAME = input()
########################################################################################
# Do not change anything above this line
########################################################################################

# Use INPUT_FILE_NAME variable to read the file instead of 'matrix_data.txt'
# Enter your code here

def get_matrix(file_name): # function to get the matrix orders and matrices from the file name
    matrix_data_list = [] # new list with all the data 
    with open(file_name) as my_file:# open the input file
        number_of_matirces = int(my_file.readline())# read the first line in the matrix list and obtain the number of matrices given in the file
        for line in my_file:# go through each line in the file starting from the second line
            matrix_data_list.append(line.strip())# remove newline breaks and add the obtained string in each line to a list
        matrix_list = []# create a new list to obtain the matrices only, separately
        for index, item in enumerate(matrix_data_list):# go through each item in the matrix data list
            if len(item) == 1:# get the length of the string and obtaion length is == 1, if it is that means its an order given
            # append the next values in the list from the order to the end row of the matrix till the next order is found, here matrix is obtained separately
                matrix = []
                for length in range(1, int(item) + 1):
                    matrix.append(list(map(int, matrix_data_list[index + length].split(","))))
                matrix_list.append(matrix)# append the matrix obtained to a list of matrices
            else:
                continue # continue the function for rows in the matrix till another order value found
    return matrix_list # return the matrix value


all_matrices = get_matrix(INPUT_FILE_NAME)  # getting all the matrices by calling the function


def get_minor_matrix(matrix, row_no,column_no):  # function to get the minor matrix when matrix, number of rows and number of columns are given.
    minor_matrix = [] # new list to obtain the minor matrix
    for index, item in enumerate(matrix): # go through each item in the matrix and get each row and its index
        if index == row_no:# eliminate the row_no
            continue
        else:# append the other rows to the minor_matrix
            new_item = item.copy()# get the copy of the item to avoid changes in the original matrix
            minor_matrix.append(new_item)#append that copied row
    # get values to the length of the matrix to delete the column number from each row one by one        
    for value in range(len(minor_matrix)):
        del minor_matrix[value][column_no]

    return minor_matrix # return the minor matrix


def get_determinant(matrix):# function to get the determinant 
    length = len(matrix) # obtain the length of the matrix which is the order
    if length == 1: #return the only value in the matrix if the matrix is 1 x 1
        return matrix[0][0]  
    if length == 2:#return the determinant from the formula (ad-bc) if the matrix is 2 x 2
       return matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0]
    determinant = 0 # set the initial determinant value to zero
    for count in range(length):# obtaining counts for order of matrix in order to multiply values in the first row by the relevant minor matrices 
        minor = get_minor_matrix(matrix,0,count)# get minor matrix by elimanating the first row and the count column
        minor_determinant = get_determinant(minor)# get determinant of the obtained minor matrix,this will continue till 1x1 matrix is obtained
        determinant += ((-1) ** count)*matrix[0][count]* minor_determinant# add determinant by multiplying each value in the first row by the relevant minor matrix
    return determinant # return the determinant value

def get_cofactor_matrix(matrix):# function to find the cofactor matrix of a given matrix
    cofactor_matrix = []#empty list to store the final cofactor matrix
    for row in range(len(matrix)): #Go through each row of the matrix
        cofactor_row = [] #empty list to store one row of the cofactor matrix
        for col in range(len(matrix)):# Go through each column of the matrix
            minor_matrix = get_minor_matrix(matrix, row, col) # Get the minor matrix by removing the current row and column
            det_minor_matrix = get_determinant(minor_matrix) # Find the determinant of the relevant minor matrix
            cofactor = ((-1) ** (row+col)) * det_minor_matrix # Multiply the determinant by (-1)^(row+col) to get the cofactor
            cofactor_row.append(cofactor) # Add the cofactor to the current cofactor row
        cofactor_matrix.append(cofactor_row) # add the row to final matrix
    return cofactor_matrix # return the cofactor matrix

def compute_transpose(matrix):  # creating the transpose matrix
    transpose_matrix = [] # empty list to store the transpose of the matrix
    for value in range(len(matrix[0])): # Loop over the number of columns in the obtained matrix
        transpose_row = [] # new row to get each row of the matrix
        for row in matrix: # go through each row in the matrix
            transpose_row.append(row[value]) #  Append the element at the current column index to the transpose row
        transpose_matrix.append(transpose_row) # add the created row to the matrix
    return transpose_matrix  # Return the transposed matrix

def get_inverse_matrix(matrix):# function to find the inverse of a given square matrix
    determinant = get_determinant(matrix) # find determinant of the given matrix
    inverse_det = 1 / determinant # get reciprocal of the determinant
    adjoint_of_matrix = compute_transpose(get_cofactor_matrix(matrix)) # get adjoint matrix by getting the transpose of the cofactor matrix
    inverse_matrix = [] # list to create inverse matrix
    for item in adjoint_of_matrix: # go through each row of the adjoint matrix
        inverse_row = [] # creating a row of the inverse matrix
        for item2 in item: # going through each value in the selected row of the matrix
            new_value = item2 * inverse_det # multiply the value by inverse of the determinant 
            inverse_row.append(new_value) #append the multiplied value to the new row
        inverse_matrix.append(inverse_row) # append the created row to the inverse matrix
    return inverse_matrix # return the inverse matrix


def display_matrix(matrix, number):# function to display the matrices
    print(f"Inverse of Matrix {number}:") 
    for row in matrix:
        print("".join(f"{elem + 0.0:7.2f}" for elem in row)) # join each item in the inner list in the 2d list and print them here +0.0 added to avoid error due to -0.0
  


for index, item in enumerate(all_matrices): # calling function to each matrix in the obatain list of matrices from the file
    inverse_matrix = get_inverse_matrix(item) # get inverse of each matrix
    display_matrix(inverse_matrix, index + 1) # print the inverse of each matrix

