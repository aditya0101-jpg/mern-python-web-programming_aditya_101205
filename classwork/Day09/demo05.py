#elif condition

#finding max of two numbers using elif condition

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

max_num = 0
if num1 > num2:
    max_num = num1      

elif num2 == num1:
    max_num = num1
    print("Both numbers are equal.")    

else:
    max_num = num2
    print(f"The maximum number is: {max_num}")