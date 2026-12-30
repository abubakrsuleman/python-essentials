#Assiging Values to Variables
a = 1
b = 2
print("a: ",a, "b: ",b)
# Conditional Evaluations using basic if statements to compare variables against specific conditions and determine the appropriate outcomes.

# If a is equal to 1 via a == 1 it returns True, the variable a is One; otherwise, it is Not One.
print('\nVariable a Is: ','One' if (a == 1) else 'Not One')
# if a % 2 returns remainder 0 that means the number is Even otherwise it's odd.
print('\nVariable a Is: ','Even' if (a % 2 == 0) else 'Odd')

# b is not one as 2 == 1 is False returning Not One as output.
print('\nVariable b Is: ','One' if (b == 1) else 'Not One')
# b is even as 2 / 2 = 1 with remainder 0 proving b = 2 is an even number.
print('\nVariable b Is: ','Even' if (b % 2 == 0) else 'Odd')

# Compares variables a and b; if a is greater than b, max is assigned the value of a; otherwise, max is assigned the value of b.
max = a if (a > b) else b
print('\nGreater Than Is:', max) # should return 2 as b = 2 and a = 1 and 2 > 1 is True and 1 > 2 is False.