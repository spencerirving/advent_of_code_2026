import math

def read_file():

    with open("input.txt", "r", encoding="utf-8") as file:
        txt = []
        for line in file:
            txt.append(line.strip())
    return txt


def count_squares(treemap):
    squares = 0

    positions = []
    for i in range(len(treemap)):
        row = treemap[i]
        for j in range(len(row)):
            if row[j] == "#":
                positions.append((i, j))
        
    for pos in positions:
        i, j = pos
        for k in range(1, len(treemap)):
            if i + k < len(treemap) and j + k < len(treemap[0]):
                if treemap[i][j+k] == "#" and treemap[i+k][j] == "#" and treemap[i+k][j+k] == "#":
                    squares+=1
                
    return squares

def has_tree(r, c, treemap):
    return 0 <= r < len(treemap) and 0 <= c < len(treemap[r]) and treemap[r][c] == "#"

def count_rotated_squares(treemap):
    positions = []
    for i in range(len(treemap)):
        row = treemap[i]
        for j in range(len(row)):
            if row[j] == "#":
                positions.append((i, j))

    seen = set()

    for i in range(len(positions)):
        r1, c1 = positions[i]
        for j in range(len(positions)):
            if i == j: 
                continue

            r2, c2 = positions[j]
            dr = r2 - r1
            dc = c2 - c1

            if has_tree(r1-dc, c1+dr, treemap) and has_tree(r1+dr-dc, c1+dc+dr, treemap):
                corners = tuple(sorted([(r1,c1), (r2, c2), (r1-dc, c1+dr), (r1+dr-dc, c1+dc+dr)]))
                seen.add(corners)

    return len(seen)


def assert_equal(actual, expected):
    if actual != expected:
        raise AssertionError(f"Expected: {expected}, but got: {actual}")


################################
# Part 1 Tests
################################
# 1 square each
MAP_P1_1A = ["#...#", ".....", ".....", ".....", "#...#"]
MAP_P1_1B = [".#..#", ".....", ".....", ".#..#", "....."]
MAP_P1_1C = [".....", ".##..", ".##..", ".....", "#.###"]
MAP_P1_1D = [".##.#", "##.##", ".#.#.", ".##.#"]

# 2 squares each
MAP_P1_2A = ["#..#", ".##.", ".##.", "#..#"]
MAP_P1_2B = ["#...#", ".....", "..#.#", ".....", "#.#.#"]
MAP_P1_2C = ["#...#..", ".......", "..#...#", ".......", "#...#..", ".......", "..#...#"]
MAP_P1_2D = [".##..", ".##.#", ".....", "#.##.", "..##."]

# 5 squares (4 small + 1 large)
MAP_P1_5 = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]

# 30 squares
MAP_P1_30 = ["#####", "#####", "#####", "#####", "#####"]

def run_part1_tests():
    assert_equal(count_squares(MAP_P1_1A), 1)
    assert_equal(count_squares(MAP_P1_1B), 1)
    assert_equal(count_squares(MAP_P1_1C), 1)
    assert_equal(count_squares(MAP_P1_1D), 1)

    assert_equal(count_squares(MAP_P1_2A), 2)
    assert_equal(count_squares(MAP_P1_2B), 2)
    assert_equal(count_squares(MAP_P1_2C), 2)
    assert_equal(count_squares(MAP_P1_2D), 2)

    assert_equal(count_squares(MAP_P1_5), 5)
    assert_equal(count_squares(MAP_P1_30), 30)
    print("// All Day 3 Part 1 example test cases passed.")

################################
# Part 2 Tests
################################
# 1 square each
MAP_P2_1A = ["#...#", ".....", ".....", ".....", "#...#"]
MAP_P2_1B = [".#...", "....#", ".....", "#....", "...#."]
MAP_P2_1C = ["..#..", ".....", "#...#", ".....", "..#.."]
MAP_P2_1D = ["....#..", ".......", "#......", ".......", "......#", ".......", "..#...."]

# 6 squares each (4 small + 1 medium + 1 large)
MAP_P2_6A = ["#..#..#", ".......", ".......", "#..#..#", ".......", ".......", "#..#..#"]
MAP_P2_6B = ["..#....", "....#..", ".#....#", "...#...", "#....#.", "..#....", "....#.."]

# 5 squares
MAP_P2_5 = [".####", ".##.#", "##.##", ".#.#.", ".##.#"]

# 196 squares
MAP_P2_196 = ["#######", "#######", "#######", "#######", "#######", "#######", "#######"]

def run_part2_tests():
    assert_equal(count_rotated_squares(MAP_P2_1A), 1)
    assert_equal(count_rotated_squares(MAP_P2_1B), 1)
    assert_equal(count_rotated_squares(MAP_P2_1C), 1)
    assert_equal(count_rotated_squares(MAP_P2_1D), 1)

    assert_equal(count_rotated_squares(MAP_P2_6A), 6)
    assert_equal(count_rotated_squares(MAP_P2_6B), 6)

    assert_equal(count_rotated_squares(MAP_P2_5), 7)
    assert_equal(count_rotated_squares(MAP_P2_196), 196)
    print("// All Day 3 Part 2 example test cases passed.")



def main():
    treemap = read_file()

    print("Day 3, Part 1\n")

    ## test cases
    run_part1_tests()

    print("// Final result for part 1")
    print(count_squares(treemap))


    print("\nDay 3, Part 2\n")

    ## test cases
    run_part2_tests()

    print("// Final result for part 2")
    print(count_rotated_squares(treemap))


if __name__ == "__main__":
    main()