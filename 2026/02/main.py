# First part

pattern = "roygbv"

def first():
    position = 0
    result = 0

    with open("data.txt", "r") as file:
        while True:
            char = file.read(1).strip()
            if not char:
                break
            new_position = pattern.find(char)

            if new_position > position:
                result += new_position - position
            else:
                result += len(pattern) - position + new_position

            position = new_position

    print("First: {}".format(result))

first()

# Second part

def second():
    result = 0
    print("Second: {}".format(result))

second()
