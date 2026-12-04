def Addition (iNo1 ,  iNo2):
  iAns = 0
  iAns = iNo1 + iNo2
  
  return iAns
    



iValue1 =0 
iValue2=0
iResult =0

print("Enter a First Number:")
iValue1 = int(input())
    
print("Enter a Second Number:")
iValue2 =int(input())

iResult = Addition(iValue1,iValue2)

print("Addition of the Numbers is:%d\n", iResult)

    
    
