labels = ["A", "B", "C", "D"]
values = [1, 2, 3, 4]
data = [("A", 1), ("B", 2)]

new_dict = {}

for l, v in list(zip(labels, values)):
    if l not in new_dict:
        new_dict[l] = []
    new_dict[l].append(v)


for l, v in list(zip(labels, values)):
    new_dict.setdefault(l, []).append(v)
