fruit = {}                   #{'Apple' :1,'Banana' :1, 'apple' :1}  Apple will be stored here with key 1, so on
def addone(index):                    #length of dictionary = 3 ^
    if index in fruit:
        fruit[index] += 1
    else:
        fruit[index] = 1
addone('Apple')                                      # A. 1
addone('Banana')                                     # B. 2
addone('apple')                                      # C. 3                   /Correct
print(len(fruit))                                    # D. 4
