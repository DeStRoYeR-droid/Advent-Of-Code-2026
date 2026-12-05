import heapq

diction = dict()
with open("./input.txt", "r") as f:
    try:
        while (val := int(f.readline())):
            if (val in diction):
                diction[val] += 1
            else:
                diction[val] = 1
    except ValueError or TypeError:
        pass

# Part 1
items = [[v, k] for k, v in diction.items()]
selected = heapq.nlargest(3, items)
print (selected)

result = 1
for _, v in selected:
    result *= v
print (f"Result for part 1 = {result}")

# Part 2
items = [[v, k] for k, v in diction.items()]
selected = heapq.nsmallest(3, items)
print (selected)

result = 1
for _, v in selected:
    result *= v
print (f"Result for part 2 = {result}")