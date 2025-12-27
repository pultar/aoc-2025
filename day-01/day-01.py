#!/usr/bin/env python3

import sys

def convert_number(line):
        direction = line[0]
        number = int(line[1:])
        if direction == 'L':
            number *= -1
        return number, direction

def first_part():
    position = 50
    num_zeros = 0
    for line in lines:
        change, _ = convert_number(line.strip())
        position = (position + change) % 100
        if position == 0:
            num_zeros += 1
    print(num_zeros)

def second_part():
    position = 50
    num_zeros = 0
    for line in lines:
        change, direction = convert_number(line.strip())
        position_old = position
        position = (position_old + change) % 100
        num_zeros += abs(change) // 100
        if direction == 'L' and position > position_old and position != 0 and position_old != 0:
             num_zeros += 1
        elif direction == 'R' and position < position_old and position != 0 and position_old != 0:
             num_zeros += 1
        if position == 0:
             num_zeros += 1
    print(num_zeros)

lines = list()
for line in sys.stdin:
     lines.append(line)

first_part()
second_part()