def test(l1):
	result = {}
	for item in l1:
		result[item[0]] = item[1:]
	return result

students = [[1, 'Prachi ', 'V'], [2, 'Parul', 'V'], [3, 'Bhavika', 'VI'], [4, 'Yami', 'VI']]

print("\nOriginal list of lists:")
print(students)
print("\nConverted  lists to a dictionary:")
print(test(students))