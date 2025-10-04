n=int(input("enter the number who's sum you want to find"))
sum=0
for i in range (1,n+1):
    sum=sum+i
print("\n sum: ",sum)

n1=int(input("enter the value for n1: "))
print("number from {0} to {1}". format(n1,1))
for i in range (n1,0,-1):
    print(i)
