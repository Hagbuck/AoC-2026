print('--- Day 2: Fulminating Farmland ---')
print('---          2026-12-02         ---')

print('> Reading input file ...')
with open('input_day_2.txt', 'r') as file:
    input_list = [line.strip() for line in file]

print('> Computing ...')

pattern = 'roygbv'

##
# Compute total distance browse by the roboto from a sequence
#
def compute_distance(seq):
    step = 0

    for wp in seq:
        step_to_next = 1
        while pattern[(step + step_to_next) % len(pattern)] != wp:
            step_to_next += 1
        step += step_to_next

    return step

##
# Compute the distance between to waypoint, it refer to the pattern variable
#
def compute_pattern_distance_between(start, end):
    beg = pattern.index(start)
    step = 1

    while pattern[(beg + step) % len(pattern)] != end:
        step += 1

    return step

##
# From a sequence, compute the maximized sequence possible
#
def maximize_seq(seq):
    new_seq = ''
    size_goal = len(seq)

    # Initial start position is the first waypoint
    curr_position = pattern[0] # 'r'

    # Until the new sequence reach the same size as the input sequence
    while len(new_seq) < size_goal:
        # A set with the unique values remain into the sequence
        wps_availables = set(seq)

        # Considering the first waypoint from the SET is the next waypoint with maximal distance from our position
        max_wp = wps_availables.pop()
        max_distance = compute_pattern_distance_between(curr_position, max_wp)

        # Browse all others possibilities
        while len(wps_availables):
            wp = wps_availables.pop()
            dist = compute_pattern_distance_between(curr_position, wp)

            # The current waypoint is further than the previous register, so save it
            if dist > max_distance:
                max_distance = dist
                max_wp = wp

        # Remove the further waypoint from the sequence (to avoid recatch it)
        idx = seq.index(max_wp)
        seq = seq[:idx] + seq[idx+1:]

        # Add this waypoint to the maximized sequence
        new_seq += max_wp
        # And save this waypoint as our new position
        curr_position = max_wp

    return new_seq

for seq in input_list:
    print('------------------------------------------------------------------------------------------')
    print('> Result of part 1 is ' + str(compute_distance(seq)))
    max_seq = maximize_seq(seq)
    print('> ' + seq + ' maximized in ' + max_seq + ' and give a result of ' + str(compute_distance(max_seq)))
