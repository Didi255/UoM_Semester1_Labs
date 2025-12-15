x = True #Condition for negative numbers
while x is True:
    num = int(input())
    # Terminating if the input is negative
    if num < 0:
        x = False
    #Checking if prime or composite
    else:
        if num == 0 or num ==1 :
            print("non-prime")
        elif num == 2 or num == 3:
            print("prime")
        else :
            ch1 = int(num ** 0.5) #get sqrt
            ch2 = ch1 + 1
            # check if there is a remainder when num divided by a value greater than or equal to two
            for i in range (2,ch2): #suitable range given to checking values
                if num % i == 0:
                    print("non-prime")
                    break #loop will break if number is prime
            # checks for all values within the given range and if not non-prime then prime.
            else:
                print("prime")