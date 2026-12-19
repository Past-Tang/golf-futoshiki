import os
i, *file = open('/input/' + os.listdir('/input')[0])
i = int(i)
rows = [int(cell) for line in file[:i] for cell in line.split()]
def main():
    if all(rows):
        return rows
    j = rows.index(0)
    for row in range(1, i + 1):
        if row not in rows[j - j % i:][:i] + rows[j % i::i]:
            rows[j] = row
            if all((rows[int(value[0]) * i + int(value[2]) - i - 1] or i) > (rows[int(value[6]) * i + int(value[8]) - i - 1] or 1) if '>' in value else (rows[int(value[6]) * i + int(value[8]) - i - 1] or i) > (rows[int(value[0]) * i + int(value[2]) - i - 1] or 1) for value in file[i + 1:]) and main():
                return rows
    rows[j] = 0
print(*main(), file = open('/output/' + os.listdir('/input')[0][:-2] + 'out', 'w'))