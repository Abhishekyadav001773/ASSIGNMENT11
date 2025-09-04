# Write a python script to print the first 10 multiples of N in reverse order.

n=int (input("Enter a Number"))

print (f"First 10 Multiples {n} in reverse order")

for i in range (10,0,-1):
    print (i*n)