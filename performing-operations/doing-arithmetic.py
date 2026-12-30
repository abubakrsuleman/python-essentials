#Initalising the variables to be used
a = 8
b = 2

#Showcasing Addition operations in Python
print('Addition:\t',a,'+',b,'=',a + b )
#Showcasing Subtraction operations in Python
print('Subtraction:\t',a,'-',b,'=',a - b )
#Showcasing Multiplication operations in Python
print('Multiplication:\t',a,'x',b,'=',a * b )
#Showcasing Division and Floor Division operations in Python
# Division, divdes two numbers and always returns a float, even if result is an whole number/integer.
print('Division:\t',a,'÷',b,'=',a / b )
# Floor Division, divdes two numbers and rounds the result down to the nearest whole number/integer with no floating point value.
# Caution, Floor Division rounds down towards negative infinity NOT towards zero.
print('Floor Division:\t',a,'÷',b,'=',a // b )
#Display the remainder after dividing the numbers.
print('Modulo:\t',a,'%',b,'=',a % b ) # should return 0 as 8/2 = 4 with nothing remaining.
#Displaying Exponent/powers/indices raising the first operand 8 with the second operand of 2 which is 8^2/8² which is basically 8 squared so the answer should be 64. If it was 8^3 it be 8 cubed which would make the answer/result be 512.
print('Exponent(Squared):\t',a,'² = ',a ** b, sep = "")

cubed = 3
print('Exponent(Cubed):\t',a,'³ = ',a ** cubed, sep = "")

#Division with Negative Numbers
c = -7
print('Division with Negative Numbers:\t',c,'÷',b,'=',c / b ) # returns as float
print('Floor Division with Negative Numbers:\t',c,'÷',b,'=',c // b ) # rounds down to -4 as -4 is smaller than -3 and -3.5 becomes -4 and it does NOT round towards zero.