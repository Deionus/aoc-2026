from runner import go


def process(input: str):
    lines = input.split("\n")

    trees = []
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == "#":
                trees.append((x, y))

    return trees


def part1(input):
    tree_set = set(input)
    tree_list = input

    squares = 0
    for t in range(len(tree_list)-1):
        for n in range(t+1, len(tree_list)):
            tree = tree_list[t]
            next_tree = tree_list[n]

            # Trees are on different rows
            if tree[1] != next_tree[1]:
                break

            # Check for trees that make a square
            distance = next_tree[0] - tree[0]
            if (tree[0], tree[1]+distance) in tree_set and (next_tree[0], next_tree[1]+distance) in tree_set:
                squares += 1

    return squares


def part2(input):
    tree_set = set(input)
    tree_list = input

    seen = []
    for t in range(len(tree_list)-1):
        for n in range(t+1, len(tree_list)):
            tree = tree_list[t]
            next_tree = tree_list[n]

            distance_x = next_tree[0] - tree[0]
            distance_y = next_tree[1] - tree[1]

            tree_3 = (tree[0]+distance_y, tree[1]-distance_x)
            tree_4 = (next_tree[0]+distance_y, next_tree[1]-distance_x)
            
            if tree_3 in tree_set and tree_4 in tree_set:
                new_square = {tree, next_tree, tree_3, tree_4}
                if not new_square in seen:
                    seen.append(new_square)

    return len(seen)


go(process, part1, part2)
