print('--- Day 3: Foggy Forest ---')
print('---      2026-12-03     ---')

print('> Reading input file ...')
with open('input1.txt', 'r') as file:
    input_list = [line.strip() for line in file]

## Display the map properly
def display_map(m):
    out_str = ''

    for line in m:
        for c in line:
            out_str += c
        out_str += '\n'

    print(out_str)



def count_square(m):
    total_squares = 0
    # Looking for a tree to start a square, so it can be on last col or row
    for y in range(0, len(m) - 1):
        line = m[y]

        for x in range(0, len(line) - 1):
            if m[y][x] == '#':
                total_squares += get_nb_square_from_pos(m, x, y)

    return total_squares

"""
" Search all Square possible from the (f_x, f_y) position
"
" First, looking for all trees in the bottom right corner of the tree
" and compute the vector distance between both tree
" Then check if a square exist for this combinaison
"""
def get_nb_square_from_pos(m, f_x, f_y):
    nb_squares = 0

    for y in range(f_y, len(m)):
        for x in range(f_x + 1, len(m[f_y])):

            if m[y][x] == '#':
                vec = (x - f_x, y - f_y)
                #print(f'> Second tree find for({f_x}:{f_y}) at ({x}:{y}) with a vec of {vec}')

                x2 = f_x - vec[1]
                y2 = f_y + vec[0]

                x3 = x2 + vec[0]
                y3 = y2 + vec[1]

                if y2 >= 0 and y2 < len(m) and x2 >= 0 and x2 < len(m[y2]) and \
                    y3 >= 0 and y3 < len(m) and x3 >= 0 and x3 < len(m[y3]) and \
                    m[y2][x2] == '#' and\
                    m[y3][x3] == '#':

                    print(f'>\t Square find at ({f_x}:{f_y}) ({x}:{y}) ({x2}:{y2}) ({x3}:{y3}) ')
                    nb_squares += 1
    return nb_squares

"""
" Search all Square possible from the (f_x, f_y) position
"""
"""def get_nb_square_from_pos(m, f_x, f_y):
    nb_squares = 0

    for x in range(f_x + 1, len(m[f_y])):
        if m[f_y][x] == '#':
            dist = x - f_x

            x2 = f_x + dist
            y2 = f_y + dist

            if y2 < len(m) and x2 < len(m[y2]) and m[y2][f_x] == '#' and m[y2][x2] == '#':
                #print(f'> Square find at ({f_x}:{f_y}) ({x2}:{y2})')
                nb_squares += 1
    return nb_squares
"""

print('> Computing ...')
display_map(input_list)
print(f'> Number of square : {count_square(input_list)}')


