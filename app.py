n=int(input("Enter a number: "))
print(n)
while n!=1:
    if n%2==0:
        n=n//2
        print(n)
    else:
        n=3*n+1
        print(n)




def add(a,b):
    return a+b
sum=add(10,20)
print("Sum:",sum)       



def subtract(a,b):
    return a-b
sub=subtract(20,10)
print("Subtraction:",sub)


