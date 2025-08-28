#Find the maximum number in a list
list=[1,5,7,9,3,4]
list.sort()
for i in range(len(list)-1,-1,-1):
    print(list[i])
    break
           