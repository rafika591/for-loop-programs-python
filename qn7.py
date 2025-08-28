#Factorial of a number
n=int(input("Enter the number:"))
fact=1
for i in range(n,1,-1):
    fact=fact*i
print(fact)