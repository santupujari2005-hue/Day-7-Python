#1.print numbers from 1 to 100
i=1
while i<=100:
    print(i)
    i+=1

#2.Print numbers from 100 to 1
i=100
while i>=1:
    print(i)
    i-=1

#3.print the multiplication table of a number n.
i=1
n=int(input("n:"))
while i<=10:
    print(n*i)
    i+=1
#Revers of multiplication
i=10
n=int(input("n:"))
while i>=1:
    print(n*i)
    i-=1
#4.print the elements of the following list using a loop:
#[1,4,9,16,25,36,49,64,81,100]
nums=[1,4,9,16,25,36,49,64,81,100]
idx=1
while idx<len(nums):
    print(nums[idx]) #nums[0],nums[1],.........
    idx+=1

#5.Search for a number x in this tuple using loop:
#[1,4,9,16,25,36,49,64,81,100]
num=(1,4,9,16,25,36,49,64,81,100)
x=36
i=0 #initialization
while i<len(num):
    if(num[i]==x):
        print("Found at idx",i)
    i+=1
