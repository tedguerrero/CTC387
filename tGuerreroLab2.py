#Ted Guerrero
#CTC387
#Lab 2

print("Let's convert binary to decimal!")
print("\n")

#fetch input for binary

bit1 = int(input("Enter the first bit (left to right):"))
bit2 = int(input("Enter the second bit (left to right):"))
bit3 = int(input("Enter the third bit (left to right):"))
bit4 = int(input("Enter the fourth bit (left to right):"))
bit5 = int(input("Enter the fifth bit (left to right):"))
bit6 = int(input("Enter the sixth bit (left to right):"))

if (bit1 == 1):
    Pbit1 = 2**5
else:
    Pbit1 = 0
    
if (bit2 == 1):
    Pbit2 = 2**4
else:
    Pbit2 = 0

if (bit3 == 1):
    Pbit3 = 2**3
else:
    Pbit3 = 0

if (bit4 == 1):
    Pbit4 = 2**2
else:
    Pbit4 = 0

if (bit5 == 1):
    Pbit5 = 2**1
else:
    Pbit5 = 0

if (bit6 == 1):
    Pbit6 = 2**0
else:
    Pbit6 = 0

digtotal = Pbit1+Pbit2+Pbit3+Pbit4+Pbit5+Pbit6

print("The decimal of your binary entry is: ",digtotal)
print("\n")



