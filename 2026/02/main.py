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
    instructions = {}

    with open("data.txt", "r") as file:
        while True:
            char = file.read(1).strip()
            if not char:
                break
            if char in instructions:
                instructions[char] += 1
            else:
                instructions[char] = 1

    result = 0
    instruction_index = 0

    while instructions:
        instruction_count = 0 if pattern[instruction_index] not in instructions else instructions[pattern[instruction_index]]

        result += (len(pattern) * instruction_count) - 1

        if pattern[instruction_index] in instructions:
            del instructions[pattern[instruction_index]]

        instruction_index -= 1
        if instruction_index < 0:
            instruction_index = len(pattern) - 1
    
    result += 1

    print("Second: {}".format(result))

second()
