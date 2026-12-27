print('-----------------------  Welcome to the Concert Program Planner! ---------------------')

pieces = ['Carnival Overture', 'Song to the Moon', 'Silent Woods']
print(f'Opening piece: {pieces[0]}')
print(f'Closing piece: {pieces[-1]}')

print(f'Number of pieces: {len(pieces)}')

print(pieces)
pieces.append('Slavonic Dance No. 8')
pieces.insert(3, 'Slavonic Dance No. 1')

extra_pieces= ['Serenade for Strings', 'Cello Concerto in B Minor']
pieces.extend(extra_pieces)
pieces.remove('Song to the Moon')


removed_piece = pieces.pop()
print(f'Removed from the program: {removed_piece}')
pieces[1] = 'Romance for Violin'

print(pieces)

def find_piece(piece, program):
    if piece in program:
        return f'{piece} is piece number {program.index(piece) + 1}.'
            
    return f'{piece} is not in the program.'



half = len(pieces) // 2
before_intermission = pieces[0:half]
print(f'Before intermission: {before_intermission}')


after_intermission = pieces[half:]
print(f'After intermission: {after_intermission}')

opening, *middle, closing = pieces

print(opening)
print(middle)
print(closing)


