try:
    #getting matrices as input
    def getting_matrix_input(m,n,name):
        print(f"Enter Matrix {name}: ")
        matrix = []
        for value in range(m):
            row = list(map(int,input().split()))
            if len(row) != n:
                print("Invalid Matrix")
                exit()
            else:
                matrix.append(row)
        return matrix
    #creating the transpose matrix
    def creating_transpose(matrix):
        transpose_B = []
        for value in range(len(matrix_B[0])):
            transpose_row = []
            for row in matrix_B:
                transpose_row.append(row[value])
            transpose_B.append(transpose_row)
        return transpose_B
    # multiplying the matrices
    def multiplied_matrix(matrix_A,transpose_B,m,n):
        global C
        for i in range(m):
            for j in range(m):
                for k in range(n):
                    C[i][j] += matrix_A[i][k] * transpose_B[k][j]
        return C
    # printing the final output
    def print_final_output(matrix):
        for row in matrix:
            print(*row)
        return

    m, n = map(int,input("Enter the dimension: ").split(","))# taking rows and columns of the matrix
    matrix_A = getting_matrix_input(m,n,"A") # getting the first matrix
    matrix_B = getting_matrix_input(m,n,"B") # getting the second matrix
    C = [[0] * m for _ in range(m)] # creating a matrix consisting 0, with the order of the multiplied matrix
    transpose_B = creating_transpose(matrix_B) # getting the transpose of the 2nd matrix
    final_matrix = multiplied_matrix(matrix_A,transpose_B, m, n)# getting the matrix after multiplying the two matrices
    print_final_output(final_matrix)

except ValueError:
    print("Error")
