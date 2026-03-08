import sys
sys.set_int_max_str_digits(128371)
#this is just because i wanna try do 999999999999999999999999999999999
n=int(input("Enter a Number"))
p=int(input("Enter another number"))
r=1
for e in range (p):
    r=r*n
    print(r)