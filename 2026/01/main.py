# First part

def first():
    ids = {}

    with open("data.txt", "r") as file:
        for line in file:
            line = int(line.strip())
            if line in ids:
                ids[line] += 1
            else:
                ids[line] = 1

    counts = list(ids.values())
    counts.sort()

    result = 1
    for id in ids:
        if ids[id] >= counts[-3]:
            result *= id

    print("First: {}".format(result))

first()

# Second part

def second():
    ids = {}

    with open("data.txt", "r") as file:
        for line in file:
            line = int(line.strip())
            if line in ids:
                ids[line] += 1
            else:
                ids[line] = 1

    counts = list(ids.values())
    counts.sort()

    result = 1
    for id in ids:
        if ids[id] <= counts[2]:
            result *= id

    print("Second: {}".format(result))

second()
