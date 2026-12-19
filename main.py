import os
i, *file = open('/input/' + os.listdir('/input')[0])
i = int(i)
dist = [int(token) for line in file[:i] for token in line.split()]
def main():
    if all(dist):
        return dist
    start = dist.index(0)
    for row in range(1, i + 1):
        if row not in dist[start - start % i:][:i] + dist[start % i::i]:
            dist[start] = row
            if all(dist[~i + int(line[0]) * i + int(line[2])] < (dist[~i + int(line[6]) * i + int(line[8])] or i) if '<' in line else dist[~i + int(line[6]) * i + int(line[8])] < (dist[~i + int(line[0]) * i + int(line[2])] or i) for line in file[i + 1:]) and main():
                return dist
    dist[start] = 0
print(*main(), file = open('/output/' + os.listdir('/input')[0][:-2] + 'out', 'w'))