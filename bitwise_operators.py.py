# bitwise operators are used to perform bitwise operations on binary numbers.
# The bitwise operators are:    
# & (AND) - returns 1 if both bits are 1, otherwise returns 0
# | (OR) - returns 1 if at least one bit is 1, otherwise returns 0
# ^ (XOR) - returns 1 if the bits are different, otherwise returns
# ~ (NOT) - returns the complement of the bits
# << (left shift) - shifts the bits to the left by a specified number of positions
# >> (right shift) - shifts the bits to the right by a specified number of positions
# Example of bitwise operators
a = 2 # 2 in binary is 10
b = 3 # 3 in binary is 11
print (a & b) # 2 in binary is 10, 3 in binary is 11, so the result is 2 (10 in binary)
print (a | b) # 2 in binary is 10, 3 in binary
# is 11, so the result is 3 (11 in binary)
print (a ^ b) # 2 in binary is 10, 3 in binary is 11, so the result is 1 (01 in binary)
print (~a) # 2 in binary is 10, so the result is -3 (in two's complement, 10 becomes 01, which is -3 in decimal)
print (a << 1) # 2 in binary is 10, so the result is 4 (100 in binary)
print (a >> 1) # 2 in binary is 10, so the result is 1 (1 in binary)

