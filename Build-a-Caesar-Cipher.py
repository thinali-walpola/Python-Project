print('------------------------------------  Build a Caesar Cipher  --------------------------------')


def caesar():
    text = 'hello'
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shift = 5

    shifted_alphabet = alphabet[shift:] + alphabet[:shift]

    translation_table = str.maketrans(alphabet, shifted_alphabet)

    encrypted_text = text.translate(translation_table)

    print(encrypted_text)
