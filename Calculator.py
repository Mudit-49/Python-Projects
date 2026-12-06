"""----Calculator----"""

num1=float(input("Enter num1 : "))
opr=input("Enter the Operation to execute('+','-','x','/') : ")
num2=float(input("Enter num2 : "))

match opr:
    case "+":
        print("num1 + num2 : ",num1+num2)
    case "-":
        print("num1 - num2 : ",num1-num2)
    case "x":
        print("num1 x num2 : ",num1*num2)
    case "/":
        print("num1 / num2 : ",num1/num2)
    case _:
        print("Invalid operation")


# if opr=="+":
#     print("num1 + num2 : ",num1+num2)
# elif opr=="-":
#     print("num1 - num2 : ",num1-num2)
# elif opr=="x":
#     print("num1 x num2 : ",num1*num2)
# elif opr=="/":
#     print("num1 / num2 : ",num1/num2)
# else:
#     print("Invalid operation")






