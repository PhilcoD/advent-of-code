
with open("inputs/y2019/d01.txt", "r") as f:
    content = f.read().splitlines()

part_1 = 0
for line in content:
    part_1 += int(line)//3 -2
print(part_1)

part_2 = 0
for line in content:
    f = int(line)//3 -2
    while f > 0:
        part_2 += f
        f = int(f)//3 - 2

print(part_2)
