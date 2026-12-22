print("=====read=====")
file = open("data/08_press.csv", "r", encoding="utf-8")
print(type(file))
print(file)
for i in file:
    print(i)
file.close()

print("=====readline=====")
file = open("data/08_press.csv", "r", encoding="utf-8")
print(file.readline())
file.close()

print("=====readlines=====")
file = open("data/08_press.csv", "r", encoding="utf-8")
print(file.readlines())
file.close()

with open("data/08_press.csv", "r", encoding="utf-8") as f:
    f.readlines

import csv

with open("data/08_press.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    print(type(reader))
    for row in reader:
        print(row)
