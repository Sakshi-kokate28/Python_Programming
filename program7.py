

def Addition( iNo1, iNo2):

 iAns = 0
 iAns = iNo1 + iNo2     # Business Logic
 return iAns




iValue1 = 0
iValue2 = 0
iResult = 0

print("Enter first number : \n")
iValue1 = int (input())

print("Enter second number : \n")
iValue2 = int(input())

iResult = Addition(iValue1, iValue2);      

print("Addition is : %d\n",iResult)
