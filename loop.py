n=int(input('Rows='))
for i in range(n):
    for j in range(i+1):
        print("8",end=" ")
    print()

for row in range(n):
    for col in range(n+1):
        print("$",end=" ")
    print()



m=int(input('Row:'))
number=1
for i in range(1,m+1):
    for j in range(1,i+1):
        print(number,end=" ")
        number=number+1
    print()


n=5
for i in range(n):
    print(" "*(n-i-1)+ "*" * (2*i+1))









