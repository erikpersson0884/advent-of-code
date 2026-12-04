from enum import Enum
input_file = open("input")
input_string = input_file.read()
input = list(input_string)

class Direction(Enum):
    RIGHT = 1
    DOWN = 0


def create_forest(input_string):
    forest = [[]]

    for char in input_string:
        if char == "\n":
            forest.append([])
        else:
            forest[-1].append(char)
    return forest


def find_all_trees(forest):
    tree_places = []
    for row_index, row in enumerate(forest):
        for col_index, col in enumerate(row):
            if col == "#":
                tree_places.append((row_index, col_index))

    return tree_places


def get_inline_trees(trees, active_tree, direction):
    dir_value = (direction.value + 1) % 2
    inline_trees = []

    for other_tree in trees:
        is_not_same_tree = active_tree != other_tree
        is_aligned = active_tree[direction.value] == other_tree[direction.value]
        is_after_active_tree = active_tree[dir_value] < other_tree[dir_value]
        if is_not_same_tree and is_aligned and is_after_active_tree:
            inline_trees.append(other_tree)
    return inline_trees

def trees_are_equally_far_apart(active_tree, vertical_tree, horizontal_tree):
    return vertical_tree[1] - active_tree[1] == horizontal_tree[0] - active_tree[0]

def tree_exists_in_position(trees, pos):
    return pos in trees

def get_nr_of_squares_for_tree(trees, active_tree):
    vertically_aligned_trees    = get_inline_trees(trees, active_tree, Direction.DOWN)
    horizontally_aligned_trees  = get_inline_trees(trees, active_tree, Direction.RIGHT)

    print(active_tree, vertically_aligned_trees)

    nr_of_squares = 0
    trees_in_square = []
    for horizontal_tree in horizontally_aligned_trees:
        for vertical_tree in vertically_aligned_trees:
            equally_far_apart = trees_are_equally_far_apart(active_tree, vertical_tree, horizontal_tree)
            last_tree_exists = tree_exists_in_position(trees, (horizontal_tree[0], vertical_tree[1]))
            if equally_far_apart and last_tree_exists:
                square = [active_tree, vertical_tree, horizontal_tree, (horizontal_tree[0], vertical_tree[1])]

                trees_in_square.append(square)
                nr_of_squares += 1
    return nr_of_squares, trees_in_square

def get_total_nr_of_squares(trees):
    nr_of_squares = 0
    squares = []
    for tree in trees:
        nr_of_squares_for_tree, squares_for_tree = get_nr_of_squares_for_tree(trees, tree)
        squares += squares_for_tree
        nr_of_squares += nr_of_squares_for_tree
    return nr_of_squares, squares


if __name__ == "__main__":
    forest = create_forest(input_string)
    trees = find_all_trees(forest)
    nr_of_trees, squares = get_total_nr_of_squares(trees)

    print("Total nr of trees", len(trees))
    print("There exists totally", nr_of_trees, "trees")
