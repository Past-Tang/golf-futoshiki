import os
i, *file = open('/input/' + os.listdir('/input')[0])
i = int(i)
rows = [int(token) for line in file[:i] for token in line.split()]
def main():
    if all(rows):
        return rows
    value = rows.index(0)
    for row in range(1, i + 1):
        if row not in rows[value - value % i:][:i] + rows[value % i::i]:
            rows[value] = row
            if all((rows[int(line[0]) * i + int(line[2]) - i - 1] or i) > (rows[int(line[6]) * i + int(line[8]) - i - 1] or 1) if '>' in line else (rows[int(line[6]) * i + int(line[8]) - i - 1] or i) > (rows[int(line[0]) * i + int(line[2]) - i - 1] or 1) for line in file[i + 1:]) and main():
                return rows
    rows[value] = 0
print(*main(), file = open('/output/' + os.listdir('/input')[0][:-2] + 'out', 'w'))