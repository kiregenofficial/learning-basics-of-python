
# There are only 3 types of numbers: int, float, complex
print(type(12))
print(type(13.0))
print(type(6+5j))

# Additionally, it is possible to get rid of unwanted zeros
print(.05)
print(45.)

# Scientific notation is also applicable
print(6.63e-34)

# Complex numbers are written in electrical engineering notation (using j)
print(6+5j)

# To split a complex number one can use .real and .imag functions
print((6+5j).real)
print((6+5j).imag)

# One can convert a number to another type
print(float(20))
print(int(20.0))

# We all know what a bool is, except now they are capitalized
print(True)
print(False)

# String is a sequence of characters surrounded by quotes
print('Hello')
print("World")

# Triple quotes and triple double-quotes can help to retain whitespaces and quotation
print('''Look, I am a
'multiline' string!''')

# Neighboring strings are automatically concatenated
print('Hello ' 'World')
print('Hello '
      'World')

# They can store mostly infinite numbers
# No short, long, double, unsigned is needed