import math

function_type = -1

def determine_requested_math_operation():
    global function_type
    
    print("please choose a operation from those listed: \n"+
          "1: addition\n"+
          "2: subtraction\n"+
          "3: multiplication\n"+
          "4: division\n"+
          "5: exponent\n"+
          "6: root\n"+
          "7: modulo\n")
    
    function_type = input("which operation do you require input the operation number: ")
    
    while (function_type.isdigit() == False):
        function_type = input("which operation do you require input the operation number; Please input an integer: ")
    else:
        function_type = int(function_type)
        run_operation()
    
    

def run_operation():
    global function_type
    
    num_a = 0
    num_b = 0
    
    if function_type not in range(1,7):
        print("you failed to input a permitted operation")
        determine_requested_math_operation()
    
    num_a = float(input("first number: "))
    num_b = float(input("second number: "))
    
    if (function_type == 1):
        num_out = num_a + num_b
        print("1 was selected")
    elif (function_type == 2):
        num_out = num_a - num_b
        print("2 was selected")
    elif (function_type == 3):
        num_out = num_a * num_b
        print("3 was selected")
    elif (function_type == 4):
        num_out = num_a / num_b
        print("4 was selected")
    elif (function_type == 5):
        num_out = num_a ** num_b
        print("5 was selected")
    elif (function_type == 6):
        num_out = num_a ** (1/num_b)
        print("6 was selected")
    elif (function_type == 7):
        num_out = num_a % num_b
        print("7 was selected")
    else:
        print("you failed to input a permitted operation")
        determine_requested_math_operation()
    
    
    num_out = str(num_out)
    
    print("the solution is: " + num_out)
    
    run_again = input("would you like to run this again? y/n: ")
    
    run_again = run_again[0]
    print(run_again)
    
    run_again = run_again.lower()
    print(run_again)
    
    if (run_again == "y"):
        determine_requested_math_operation()

determine_requested_math_operation()
determine_requested_math_operation()
