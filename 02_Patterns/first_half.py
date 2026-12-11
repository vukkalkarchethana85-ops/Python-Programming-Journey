#SQUARE PATTERN
for i in range(5):
    for j in range(5):
        print("*",end=' ')
    print()
    
#HALLOW SQUARE
for i in range(5):
    for j in range(5):
        if i==0 or i==4 or j==0 or j==4:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

#LEFT ANGLE TRIANGLE
for i in range(6):
    print(i*'*')
    
#INVERTED TRIANGLE
for i in range(5,0,-1):
    print(i*'*')

#RIGHT TRIANGLE
for i in range(5):
    for j in range(5):
        if i==4 or j==4 or[i,j]==[1,3] or [i,j]==[2,2] or [i,j]==[3,1]:
            print('*',end=' ')
        elif [i,j]==[3,2] or [i,j]==[3,3] or [i,j]==[2,3]:
            print('*',end=' ')   
        else:
            print(' ',end=' ')
    print( )
    
for i in range(5):
    for j in range(5):
        if j < 4 - i:
            print(" ", end=" ")
        else:
            print("*", end=" ")
    print()
    
#NUMBER TRIANGLE
for i in range(5):
    for j in range(i+1):
        print(j+1,end=' ')
    print()

for i in range(5):
    for j in range(i+1):
        print(i+1,end=' ')
    print()

            
for i in range(5):
    for j in range(i + 1):
        print(i + j + 1, end=" ")
    print()
    
for i in range(5):
    for j in range(i+1):
        print(i+1-j,end=' ')
    print()
