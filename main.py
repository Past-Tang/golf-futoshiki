import os
file, = os.scandir(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
os.chdir(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
n, *lines = open(file)
n = int(n)
rows = [int(token) for line in lines[:n] for token in line.split()]
def main():
    if all(rows):
        return rows
    start = rows.index(0)
    for value in range(1, n + 1):
        if value not in rows[start - start % n:][:n] + rows[start % n::n]:
            rows[start] = value
            if all((rows[int(line[0]) * n + int(line[2]) - n - 1] or n) > (rows[int(line[6]) * n + int(line[8]) - n - 1] or 1) if ">" in line else (rows[int(line[6]) * n + int(line[8]) - n - 1] or n) > (rows[int(line[0]) * n + int(line[2]) - n - 1] or 1) for line in lines[n + 1:]) and main():
                return rows
    rows[start] = 0
print(*main(), file=open(file.name[:-2] + "out", "w"))