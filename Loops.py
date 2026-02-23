#LOOPS IN PYTHON
#1.while loops ,
count=1
while count <=5:
    print("Hello")
    count+=1
print(count)

#next ex
#print number from 1 to 5
i=1
while i <=5:
    print(i)
    i+=1
print("Loop ended")
#print number from 5 to 1
i=5
while i>=1:
    print(i)
    i-=1
print("Loop ended")

#Break & Continue
#break:used to terminate the loop when encountered,
i=1
while i<=5:
    print(i)
    if(i==3):
        break
    i+=1
print("end of loop")
#next ex
num=(1,4,9,16,25,36,49,64,81,100)
x=36
i=0 #initialization
while i<len(num):
    if(num[i]==x):
        print("Found at idx",i)
        break
    else:
        print("finding..")
    i+=1
print("end of loop")

#continue:
i=0
while i<=5:
    if(i==3):
        i+=1
        continue
    print(i)
    i+=1