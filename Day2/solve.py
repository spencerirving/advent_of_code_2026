def read_file():

    with open("input.txt", "r", encoding="utf-8") as file:
        return str(file.read())

###########################################
# PART 1
###########################################
def calc_distance(program_input):
    increase_values = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    waypoints = "roygbv"
    current_position = 0

    distance = 0
    for i in range(0, len(program_input)):
        if increase_values[program_input[i]] == current_position:
            distance += 6
        elif increase_values[program_input[i]] > current_position:
            distance += increase_values[program_input[i]] - current_position
        else:
            distance += 6 - current_position + increase_values[program_input[i]]

        current_position = increase_values[program_input[i]]

    return distance


###########################################
# PART 2
###########################################
def rearrange(program_input):
    rearranged_input = ""

    input_hash = {}

    for i in range(0, len(program_input)):
        if program_input[i] not in input_hash:
            input_hash[program_input[i]] = 1
        else:
            input_hash[program_input[i]] += 1

    for key in "rvbgyo":
        if key in input_hash:
            rearranged_input += key * input_hash[key]

    return rearranged_input

def assert_equal(actual, expected):
    if actual != expected:
        raise AssertionError(f"Expected: {expected}, but got: {actual}")

def main():
    program_input = read_file()

    print("Day 2, Part 1\n")

    ## test cases
    assert_equal(calc_distance("roygbv"), 11)
    assert_equal(calc_distance("vbgyor"), 30)
    assert_equal(calc_distance("vvvvvv"), 35)
    print("// Test cases for calc_distance\n")

    print("// Final result for calc_distance")
    distance = calc_distance(program_input)
    print(distance)


    print("\nDay 2, Part 2\n")

    ## test cases
    assert_equal(rearrange("rybryb"), "rrbbyy")
    assert_equal(rearrange("vrvbvg"), "rvvvbg")
    assert_equal(rearrange("groovyyoyo"), "rvgyyyoooo")
    assert_equal(rearrange("roygbvroygbvroygbv"), "rrrvvvbbbgggyyyooo")
    print("// Test cases for rearrange passed")

    assert_equal(calc_distance(rearrange("rybryb")), 32)
    assert_equal(calc_distance(rearrange("vrvbvg")), 33)
    assert_equal(calc_distance(rearrange("groovyyoyo")), 55)
    assert_equal(calc_distance(rearrange("roygbvroygbvroygbv")), 103)
    print("// Test cases for rearrange and calc_distance passed\n")


    print("// Final result for rearrange and calc_distance")
    print(calc_distance(rearrange(program_input)),"\n")


if __name__ == "__main__":
    main()