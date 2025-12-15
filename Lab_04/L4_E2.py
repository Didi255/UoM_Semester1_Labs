num = int(input("Input number: "))

if num < 2:                 # eliminating numbers less than 2
    print("Invalid Input")
else:
    s = 0
    total = 0
    for x in range(1,num + 1): # checking the numbers from 1 to num+1
        for i in range(1,x):   # checking the numbers from 1 to x
            if x % i == 0:     # Recording if a proper divisor exist
                s += i
        if x < s:              # Recording number of abundant numbers
            total += 1
        s = 0
    print(f"Number of abundant numbers from 1 to {num} is {total}")