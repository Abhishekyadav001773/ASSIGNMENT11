# Write a python script to print first N odd natural numbers
n=int (input ("Enter a number-:"))

print (f"First {n} odd Natural number")

for i in  range (1,n):
    odd_Number=(i*2)
    print (odd_Number-1)