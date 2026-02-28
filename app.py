import matplotlib
#matplotlib.use('Qt5Agg')
import matplotlib.pyplot as plt
import numpy as np
import numexpr as ne 

###############the math part#############################3

print("READ: type ** for powers eg: x**2 for x^2 everything else is the same")
print("READ: everything other than +, -, *, **,(), are not yet suppourted")
input_function = input("enter function: ")

xValueapproach = input("Would you like to enter X values manually? Y/N: ").lower()
print("inf is defaulted to ±1000 in order to avoid overflow error")

if xValueapproach == "n":
    x_values_minimum = (input("Enter min x values (or type inf for pratical infinity): ")).lower()
    if x_values_minimum == "inf":
        x_values_minimum = -1000
    else:
        x_values_minimum = int(x_values_minimum) 

    x_values_maxiumum = input("enter max x values or inf again for pratical infinity: ")
    if x_values_maxiumum == "inf":
        x_values_maxiumum = 1000
    else:
        x_values_maxiumum = int(x_values_maxiumum)


    x_values = list(range(x_values_minimum,x_values_maxiumum +1 ))
elif xValueapproach == "y":
    x_values_input = input("Enter all x values seperated by spaces: ").split()
    x_values = [int(x) for x in x_values_input]
    


y_values = []

for x in x_values:
    y=ne.evaluate(input_function)
    y_values.append(y) 

############name of stuff##################
xName = input("Name of X axis:") or "X"
yName = input("Name of y axis:") or "Y"
title = input("Name of title: ") or "Graph"

plt.xlabel(xName)
plt.ylabel(yName)
plt.title(f"{title}  made by vermsk graphing calc")


#########The actual graphing################3
plt.grid()
plt.plot(x_values,y_values)
plt.show()
