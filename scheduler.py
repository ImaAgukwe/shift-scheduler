def is_working(hour, start, end):
	return hour >= start and hour < end

print(is_working(12, 9, 17))
print(is_working(9, 9, 17))
print(is_working(17, 9, 17))
print(is_working(8, 9, 17))