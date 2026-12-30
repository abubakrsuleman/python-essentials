#Assigning values
a = 2
b = 4
c = 8

#In Python, operator precedence follows similar rules to BIDMAS (Brackets, Indices, Division, Multiplication, Addition and Subtraction), determining the order in which Python evaluates mathematical expressions containing multiple operators.
#Not forcing vs forcing Addition before multiplication.
print('\nDefault Order:\t', a, '*',c,'+',b,'=',a * c + b)
print('Forced Order:\t', a, '* (',c,'+',b,') =',a *(c + b))

#Not forcing vs forcing Subtraction before Floor Division operation.
print('\nDefault Order:\t', c,'//',b,'-',a,'=', c // b - a)
print('Forced Order:\t',c,'// (',b,'-',a, ') =', c // (b - a))

#Not forcing vs forcing additon before Modulo operation.
print('\nDefault Order:\t',c,'%',a,'+',b,'=',c % a + b)
print('Forced Order:\t',c,'% (',a,'+',b, ') =', c % (a + b))

#Not forcing vs forcing additon before Exponent operation.
print('\nDefault Order:\t',c,'**',a,'+',b,'=',c ** a + b)
print('Forced Order:\t',c,'** (',a,'+',b,') =', c ** (a + b))