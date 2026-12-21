#Predict the output:

s = "Python"
print(id(s))
s = s + "3"
print(id(s))

#there will be a change in output because strings are immutable. Hence, a new string object is created for s = s+3 and assigns a new memory address.