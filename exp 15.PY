#Aim: To demonstrate the use of a Python debugger (pdb) to identify and fix
#errors in a Python program by using breakpoints, step execution, and variable inspection.
#Name: Nidhi Nandepalli
#uin : 251P092

def calculate_average(numbers):
    total = 0
    for i in range(len(numbers)):
        total = total + numbers[i]
    avg = total / len(numbers)   
    return avg

marks = [10, 20, 30, 40]
result = calculate_average(marks)
print("Average =", result)
