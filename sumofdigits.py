number= input("Enter a number: ")
lenght= len(number)

N= int(number)

sum=0
while lenght>0:
  rem= N%10
  sum+= rem
  lenght= lenght-1
  N= N//10
  
print("The sum of the digits is: ",sum)