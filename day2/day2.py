import sys, re, math
from collections import Counter
from functools import partial


letter_to_index = {
    'r' : 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5
}


def part_n(fn, lines):
    program = list(lines)[0]
    return fn(program)


def process_program_1(program):
    current_index = 0
    total_distance = 0
    for letter in program:
        index = letter_to_index[letter]
        distance = index - current_index
        if distance <= 0:
            total_distance += 6
        total_distance += distance
        current_index = index
    return total_distance


def process_program_2(program):
    #print(f'{program=}')
    letter_counts = Counter(program)
    #print(letter_counts)
    new_program = ""
    for letter in ('r', 'v', 'b', 'g', 'y', 'o'):
        new_program += (letter * letter_counts[letter])
    #print(f'{new_program}')
    return process_program_1(new_program)


part_1 = partial(part_n, process_program_1)
part_2 = partial(part_n, process_program_2)

#===


def process_input(file_path, fn):
    with open(file_path, "r") as lines:
        result = fn((line.rstrip() for line in lines))
    return result


def part_to_handler(part):
    return (part_1, part_2)[part - 1]


def get_part(arg):
    match = re.compile(r"^(1|2)$").match(arg)
    if not match:
        raise Exception(f"Bad part: {arg}")
    part = int(match.group(1))
    return part


def get_file_path(arg):
    file_path = arg
    return file_path


def validate_command_line(args):
    if len(args) != 3:
        raise Exception(f"Usage: python3 {args[0]} <part> <file_path>")

try:
    validate_command_line(sys.argv)
    part = get_part(sys.argv[1])
    file_path = get_file_path(sys.argv[2])
    handler = part_to_handler(part)
    result = process_input(file_path, handler)
    print(f"{result=}")
    exit(0)

except Exception as e:
    print(f"Error: {e}")
    exit(1)
