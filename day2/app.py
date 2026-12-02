input_file = open("input.txt")
program_instructions_string = input_file.read()

program_instructions = list(program_instructions_string)
starting_color = "r"
current_index = 0

def get_color_of_waypoint():
    pattern = list("roygbv")
    current_color = pattern[current_index % 6]
    return current_color

def go_to_waypoint(waypoint):
    global current_index

    while True:
        current_index += 1
        if get_color_of_waypoint() == waypoint:
            break


def walk_instructions(instructions):
    go_to_waypoint(starting_color)
    distance_to_starting_color = current_index

    for i in instructions:
        go_to_waypoint(i)

    return(current_index - distance_to_starting_color)

if __name__ == "__main__":
    total_steps = walk_instructions(program_instructions)
    print("A total of", total_steps, "steps")