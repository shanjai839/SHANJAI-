#1 pratical
'''
def compute_hcm(x,y):
    while y:
        x,y=y,x%y
    return x

def compute_lcm(x,y):

    hcm=compute_hcm(x,y)
    lcm=(x*y)//hcf
    return lcm

num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))

hcf=compute_hcm(num1,num2)
lcm=compute_lcm(num1,num2)

print(f"HCF of {num1} and {num2} is:{hcf}")
print(f"LCM of {num1} and {num2} is :{lcm}")


#2 pratical


while True:
    char = input("Enter a single character: ")

    if len(char) == 1:
        print("ASCII value is:", ord(char))
        break
    else:
        print("Please enter only one character")

#3
num1=float(input("Enter the number 1:"))
num2=float(input("Enter the number 2:"))
num3=float(input("Enter the number 3:"))

smallest=min(num1,num2,num3)
print(f"The smallest number in :{smallest}")



#4
principal_=input("Enter the principal amount:")
rate_=input("Enter the intrest rate(as a percentage):")
time_=input("Enter the time period (in year):")

principal=float(principal_)
rate=float(rate_)
time=float(time_)

simple=(principal*rate*time)/100


print(f"simple interest for principal {principal} at {rate}% annual interest over {time} years is :{simple}")



#5
import math
def perfect_square(start,end):
    for num in range(start,end+1):
        root=int(math.sqrt(num))

        if root*root==num:
            print(num)


start_=int(input("Enter the start num of the range:"))
end_=int(input("Enter the end number of the range:"))

print(f"Perfect square numbers between {start_} and {end_}:")
perfect_square(start_,end_)
'''





































































        








































