import math

def encrypt_transposition(plaintext: str, key: int) -> str:
    ciphertext = [''] * key
    for column in range(key):
        current_index = column
        while current_index < len(plaintext):
            ciphertext[column] += plaintext[current_index]
            current_index += key
    return "".join(ciphertext)

def decrypt_transposition(ciphertext: str, key: int) -> str:
    num_rows = math.ceil(len(ciphertext) / key)
    num_columns = key
    num_shaded_boxes = (num_columns * num_rows) - len(ciphertext)
    
    plaintext = [''] * num_rows
    column = 0
    row = 0
    
    for symbol in ciphertext:
        plaintext[row] += symbol
        row += 1
        if (row == num_rows) or (row == num_rows - 1 and column >= num_columns - num_shaded_boxes):
            row = 0
            column += 1
            
    return "".join(plaintext)