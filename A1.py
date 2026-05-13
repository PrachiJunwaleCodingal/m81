l1 = [ 'Mango', 'Banana', 'Kiwi']

print("Length of list:", len(l1))
print("First Element:", l1[0])
print("Last Element:", l1[-1])

l1.append('Papaya')
print("Updated List :", l1)

l1.remove('Kiwi')
print("Updated List :", l1)

l1.sort()
print("Sorted List:", l1)

l1.pop(1)
print("Updated List :", l1)

l1.reverse()
print("Reversed List :", l1)

print("Multiplication on List :", l1*2)

l1 = l1[:4]
print("Sliced List :", l1)

l1.clear()
print("Updated List :", l1)