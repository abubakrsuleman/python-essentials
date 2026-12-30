a = 8
b = 4
print ('Assign Values:\t\t', 'a =',a,'b =',b) # 8 is assigned to a and 4 is assigned to b.

# This adds the value of b (4) to a (8) and stores the result in a: 12
# overwriting its previous value of 8 which was stored in variable named: a
# a+= b is a shorter way of writing a = a + b
a += b 
print('Add & Assign:\t\t','a =',a,'(8 + 4)')
# This subtracts the value of b (4) to a (12) and stores the result in a: 8
# overwriting its previous value of 12 which was stored in variable named: a.
# a-= b is a shorter way of writing a = a - b
a -= b
print('Subtract & Assign:\t\t','a =',a,'(12 - 4)')
# This multiples the value of b:4 to a:8 and stores the result in a: 32
# overwriting its previous value of 8 which was stored in variable named: a.
# a*= b is a shorter way of writing a = a * b
a *= b
print('Multiply & Assign:\t\t','a =',a,'(8 x 4)')
# This divdes the value of a:32 by b:4 and stores the result in a: 8.0 instead of 8 as division always returns the result as a floating point decimal value.
# overwriting its previous value of 32 which was stored in variable named: a.
# a/= b is a shorter way of writing a = a / b
a/= b
print('Divide & Assign:\t\t','a =',a,'(32 ÷ 4)')
print('Divide & Assign(with result as Integer):\t\t','a =',int(a),'(32 ÷ 4)')

# Modulo gives the remainder when a: 8.0 is divided by b: 4 and stores the result in a: 0.0 instead of 0. This is because the previous division operation (a /= b) returned 8.0 instead of 8, as Python's division operator (/) always returns a float. Consequently, a is now a float, so the modulo operation also returns a float (0.0).
# however, if a was converted to an integer using int(a), making 8.0 into 8, the modulo operation would return 0 instead of 0.0, because both operands would then be integers.
# overwriting its previous value of 8 which was stored in variable named: a. It is 0 as 8 divided by 4 is 2 and no value is remainder. unlike 1 ÷ 3 which gives the remainder value of 1.
#1%3 gives remainding value of 1 because 3 goes into 1 0 times meaning the amount that remains/left over is 1.
#The same appiles to 5 % 3, 7 % 3, 2 % 5.
# 7 % 4 gives remainder 3, same with 11 % 4 and 15 % 4.
# a %= b is a shorter way of writing a = a % b
a %= b 
print('Modulo & Assign:\t\t','a =',a,'(8 % 4)')
print('Modulo & Assign(with result as Integer):\t\t','a =',int(a),'(8 % 4)')