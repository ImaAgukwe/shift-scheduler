def is_working(hour, start, end):
	return hour >= start and hour < end

print(is_working(12, 9, 17))
print(is_working(9, 9, 17))
print(is_working(17, 9, 17))
print(is_working(8, 9, 17))

def shifts_overlap(start1, end1, start2, end2):
    first_is_before = end1 <= start2
    second_is_before = end2 <= start1
    return not (first_is_before or second_is_before)

print(shifts_overlap(9, 13, 12, 17))
print(shifts_overlap(9, 12, 13, 17))
print(shifts_overlap(9, 12, 12, 17))
print(shifts_overlap(9, 17, 11, 14))
print(shifts_overlap(13, 17, 9, 12))