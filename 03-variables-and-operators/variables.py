
# All values are objects
print(isinstance(2026, object))
print(isinstance('Hi', object))

# And 'type converters' are actually constructors for these objects
print(float(0))
print(bool(''))

# In Python a variable points to an object in the heap
# This object contains a type and a value and is self-sustainable
variable = 123

# Because the type does not depend on the pointer, typification is dynamic
# So anywhere anytime pointer's destination can be changed
variable = 'meow'

# Memory allocation is dynamic and everything deletes automatically
# Worth noting that there are no restrictions on the variable capacity
speedOfLight = 299792458

# It is possible to assign an object to multiple variables at once
varA = varB = 10
print(varA, varB)

# Python allows to swap the values of the variables in a single operation
varA, varB = 10, 12
varA, varB = varB, varA

# And usual shortcut assignments (+=, *=, ...) are also available
varA = 12
varA += 1


