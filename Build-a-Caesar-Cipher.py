print('------------------------------------  Build a Caesar Cipher  --------------------------------')


alphabet = 'abcdefghijklmnopqrstuvwxyz'
shift = 5

shifted_alphabet = alphabet[shift:] + alphabet[:shift]

translation_table = str.maketrans(alphabet, shifted_alphabet)

print(translation_table)


