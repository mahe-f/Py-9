#prime number

i=int(input("Enter lower range: "))
u=int(input("Enter upper range: "))
print("The prime numbers in these range are :")
for num in range(i,u+1):
    if num>1:
        for i in range(2,num):
            if(num%i)==0:
                break
        else:
            print(num)