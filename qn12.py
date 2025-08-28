# Fibonacci series
n=int(input("Enter the range:"))
a,b,c=0,1,0
print(a)
print(b)
for i in range(c,n-2):
    c=a+b
    print(c)
    a,b=b,c