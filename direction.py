# WAP to access each character of string in forward and backward direction by using while loop?

# O/p = "Learning python is very easy"


text = "Learning python is very easy"

# Forward
i = 0
while i < len(text):
    print(text[i], end="")
    i += 1
print()

# Backward
i = len(text) - 1
while i >= 0:
    print(text[i], end="")
    i -= 1