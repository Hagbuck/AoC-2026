import math

print('--- Day 1: Dusty Shed ---')
print('---     2026-12-01    ---')

print('> Reading input file ...')
with open('input_day_1.txt', 'r') as file:
    input_list = [int(line.strip()) for line in file]

print('> Computing ...')

occ_dict = {}

for i in input_list:
    if i in occ_dict:
        occ_dict[i] += 1
    else:
        occ_dict[i] = 0

#print(occ_dict.items())

sorted_occurrences = sorted(
    occ_dict.items(),
    key=lambda item: item[1],
    reverse=True
)

print(sorted_occurrences)

top_3 = [value for value, count in sorted_occurrences[:3]]
print("> Top 3 : " + str(top_3))
print('> Result part 1 is : ' + str(math.prod(top_3)))

top_last_3 = [value for value, count in sorted_occurrences[-3:]]
print("> Top last 3 : " + str(top_last_3))
print('> Result part 2 is : ' + str(math.prod(top_last_3)))
