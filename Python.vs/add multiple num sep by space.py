print("Enter the number seperated by space:")
try:raw_input
except:raw_input= input
#splitting the number by space and passing it ti tie sum function
print("Sum of the Number is:"+ str(sum(int(x) for x in raw_input().split())))