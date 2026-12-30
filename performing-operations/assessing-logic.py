# This is the same premise as Logic Tables.
a = True
b = False
# AND Logic: Returns True only when BOTH inputs are True. 
print('AND Logic:')
print('a =',a,'b =',b)
print('a and a =', a and a) # True and True is True
print('a and b =', a and b) # True and False is False
print('b and a =', b and a) # False and True is False
print('b and b =', b and b) # False and False is False
#OR Logic: Returns True when AT LEAST ONE input is True.
print('\n') # creating newline, did not use in next line as writing it as '\nOR Logic' may confuse people thinking its an exclusive or logic im showing when its just regular or logic.
print('OR Logic:')
print('a =',a,'b =',b)
print('a or a=', a or a)
print('a or b=', a or b)
print('b or a=', b or a)
print('b or b=', b or b)

#XOR Logic: Returns True when EXACTLY ONE input is True. Unlike OR logic, XOR returns False when BOTH inputs are True, as it requires exclusively one input to be True and the other to be False.
print('\n')
print('XOR Logic:')
print('a =', a, 'b =', b)
print('a ^ a =', a ^ a)
print('a ^ b =', a ^ b)
print('b ^ a =', b ^ a)
print('b ^ b =', b ^ b)

#NOT Logic: Has ONLY ONE input (unlike AND, OR and XOR, which have TWO), resulting in just TWO possible input combinations rather than FOUR. Returns the OPPOSITE Boolean value of the input (True becomes False, and False becomes True).
print('\n')
print('NOT Logic:')
print('a =',a,'\t not a =',not a) # Not True(a) returns False.
print('b =',b,'\t not b =',not b) # Not False(b) returns True.