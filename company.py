# “A company provides network encryption for secure data transfer. The data string is encrypted prior to
# transmission and gets decrypted at the receiving end. But due to some technical error, the encrypted 
# is lost and the received string is different from the original string by 1 character. Arnold, a network 
# administrator is tasked with finding the character that got lost in the network...”

def findMissingCharacter(original, received):
    xor_value = 0
    for ch in original:
        xor_value ^= ord(ch)

    for ch in received:
        xor_value ^= ord(ch)

    return chr(xor_value)


original = input("Enter original string: ")
received = input("Enter received string: ")

print("Missing character is:", findMissingCharacter(original, received))