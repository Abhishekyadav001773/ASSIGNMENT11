# Write a python script to print first M multiples of N.

N=int(input("Enter the N number (N)"))
M=int (input("The M multiples of (M)"))

print (f"First{M} multiples{N}")

for i in range(1,M+1):
    print (i*5)