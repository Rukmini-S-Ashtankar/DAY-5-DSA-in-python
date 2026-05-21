# def func(value, values):
#     var = 1
#     values[0] = 44
# t = 3
# v = [1, 2, 3]
# func(t, v)
# print(t, v[0])
# # A. 1 44
# # B. 3 1
# # C. 3 44      /Correct             
# # D. 1 1

#================================
def f(i, values = []):          
    values.append(i)
    print(values)
    #return values
f(1)    #calling function
f(2)
f(3)
# A. [1] [2] [3]
# B. [1, 2,3]
# C. [1] [1,2] [1,2,3]
# D. 1 2 3


