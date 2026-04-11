
num1= int(input("Enter your frist number: "))
num2= int(input("Enter your secound number: "))
op= input("Enter any operator: + , -,*,/ ")
sum = 0
def calculator (num1,num2,op):
    #global sum
    if op == "+":
        sum= num1+num2
    elif op == "-":
        sum = num1-num2
    elif op == "*":
        sum= num1 * num2  
    elif op == "/":
        sum = num1 / num2      
    print("result = ", sum)

calculator(num1,num2,op)
calculator(10,50,"*")
