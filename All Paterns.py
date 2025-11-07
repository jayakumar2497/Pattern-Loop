print("______________Increasing Number Triangle_______________")
for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
print("______________Decreasing Number Triangle_______________")
for i in range(5,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
print("___________Right Aligned Increasing Numbers_____________")
for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    print()
print("___________Right Aligned Decreasing Numbers_____________")
for i in range(5,0,-1):
    for j in range(5-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    print()
print("___________Alphabet Triangle____________")
ch = 65
for i in range(5):
    for j in range(i + 1):
        print(chr(ch), end=" ")
        ch += 1
    print()
print("____________Repeated Alphabet Triangle____________")
ch = 65
for i in range(1,6):
    for j in range(i):
        print(chr(ch),end=" ")
    print()
    ch+=1
print("____________Continuous Alphabet Triangle___________")
ch = 65
for i in range(5):
    for j in range(i + 1):
        print(chr(65 + j), end=" ")
    print()
