#Predict the output:
lst = [10, 20, 30]
tpl = (10, 20, 30)
lst[0] = 100
tpl[0] = 100

#o/p:TypeError: 'tuple' object does not support item assignment
#line 5 generates an error because tuples are immutable and new value cannot be assigned.