# Bit Manipulation/Bitwise Manipulation.
# Originally useful on low-spec hardware to save memory and improve performance:
# - Less memory: Pack multiple yes/no flags into one byte (8 bits).
# - Chip control: Modify individual hardware bits without affecting others.
# - Faster maths: Shifts can replace certain multiplication/division operations.
# - Basic CPUs: Perform arithmetic without dedicated multiply/divide instructions.
# Less essential in everyday programming today due to more capable hardware
# and generally greater memory availability, but still important in low-level
# programming, embedded systems, networking and performance-critical code.



#Initialisng/Assigning Variables.
a = 10
b = 5

print('a =',a,'\tb =',b)
# XOR (Exclusive OR) allows two integer values to be swapped
# without explicitly creating a temporary variable.
#
# XOR returns 1 when inputs differ and 0 when they are identical.
# Unlike XOR, OR returns 1 when either or both inputs are 1.
#
# 1010 ^ 0101 = 1111 (decimal 15).
# Binary is base-2, using only 0s and 1s.

# 1010 ^ 0101 = 1111 (decimal 15) remember binary and MOST programming languages including Python counts from 0 so its 0-15 NOT 1-16.
# ----
# 1010 
# 0101
# ----
# 1111
# -----
a = a ^ b 

# 1111 ^ 0101 = 1010 (decimal 10)
# ----
# 1111 
# 0101
# ----
# 1010
# -----
b = a ^ b
# 1111 ^ 1010 = 0101 (decimal 5)
# ----
# 1111 
# 1010
# ----
# 0101
# -----
a = a ^ b

#print(a)

print('a =',a,'\tb =',b)
# Python's preferred swapping method: a, b = b, a
# Python evaluates the right-hand side first, then assigns the values
# to the left-hand variables, swapping them in one readable line
# instead of requiring three separate XOR operations.
# This is simply Because the values after = are on the right-hand side (RHS), while the variables receiving those values are on the left-hand side (LHS).
# Python evaluates the RHS first (b, a), then assigns those values to the LHS (a, b).
#a, b = b, a
#LHS   RHS
# This prevents the original values from being overwritten before they've been swapped.