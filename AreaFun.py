import math

width = input("Enter the width of the area: ")
lenght = input("Enter the lenght of the area: ")
coverage = input("Enter the coverage of the area: ")



def area(width, lenght , coverage ):
    mun = float(width) * float(lenght) / float(coverage)
    return print("The area is: " + str(math.ceil(mun)))
    
area(width, lenght, coverage)