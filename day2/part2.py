import app as part1
input_file = open("input.txt")
program_instructions_string = input_file.read()

program_instructions = list(program_instructions_string)
starting_color = "r"
pattern = list("roygbv")



def get_instructions_count(instructions):
    instruction_count: dict = {}

    for instruction in program_instructions:
        if instruction in instruction_count:
            instruction_count[instruction] += 1
        else:
            instruction_count[instruction] = 1
    return instruction_count

def distance_to_waypoint(current_waypoint, next_waypoint):
    current_waypoint_index = pattern.index(current_waypoint)
    next_waypoint_index = pattern.index(next_waypoint)

    if current_waypoint_index < next_waypoint_index:
        return next_waypoint_index - current_waypoint_index
    else:
        return 6 - (current_waypoint_index - next_waypoint_index)

def waypoints_by_distance(current_waypoint): # Returns a dict 
    distances = {}
    for waypoint in pattern:
        distances[waypoint] = distance_to_waypoint(current_waypoint, waypoint)

    distances_desc = dict(sorted(distances.items(), key=lambda item: item[1], reverse=True))
    return distances_desc

def create_optimal_instructions(instruction_count):
    optimal_instructions_list = []
    current_waypoint = starting_color
    for i in range(len(program_instructions)):
        furthest_waypoints_dict = waypoints_by_distance(current_waypoint)

        for waypoint in furthest_waypoints_dict:
            furthest_waypoint = waypoint
            
            if furthest_waypoint in instruction_count and instruction_count[furthest_waypoint] > 0:
                optimal_instructions_list.append(furthest_waypoint)
                instruction_count[furthest_waypoint] -= 1
                if instruction_count[furthest_waypoint] == 0:
                    instruction_count.pop(furthest_waypoint)
                break

    return optimal_instructions_list


if __name__ == "__main__":
    instruction_count = get_instructions_count(program_instructions)
    optimal_instructions = create_optimal_instructions(instruction_count)
    total_steps = part1.walk_instructions(optimal_instructions)
    print("A total of", total_steps, "steps")
