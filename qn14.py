str=input("Enter the string:")
count=0
for i in range(len(str)//2):
    if str[i]==str[len(str)-1-i]:
        count+=1
if count==len(str)//2:
    print("Palindrome")
else:
    print("Not palindrome")


