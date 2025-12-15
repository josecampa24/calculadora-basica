num1 = int (input("Enter first number: "))
num2 = int (input("Enter second number: "))
ope= input ("Enter operation (+, -, *, /): ") .strip()  
if ope == "+":
    res= num1 + num2
    print(f"I think the result is: {res}")

elif ope == "-":

    res = num1 - num2

    print(f"I think the result is: {res}")

elif ope == "*":

    res = num1 * num2
    print(f"I think the result is: {res}")
    
elif ope == "/":   

    res= num1 / num2
    print(f"I think the result is : {res}")  
else :
    print("Invalid operation")  
