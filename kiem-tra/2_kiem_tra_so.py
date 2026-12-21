import math

def la_so_chinh_phuong(n):
	can=math.isqrt(n)
	return can*can==n

def la_so_nguyen_to(n):
	if n < 2 or n > 100:
		return False
	if n in (2,3,5,7):
		return True
	if n % 2==0 or n % 3==0 or n % 5==0 or n % 7==0:
		return False
	return True
		
n=int(input())
if la_so_chinh_phuong(n):
	print("True")
else:
	print("False")

if la_so_nguyen_to(n):
	print("True")
else:
	print("False")


