#search an element is present or not
list=[1,2,5,4,7]
find=int(input("Enter the number to find:"))
count=0
for i in list:
    if i==find:
        count=1
if(count==1):
    print("Found element")
else:
    print("Not found")