def read_counts():
    hash = {}

    with open("input.txt", "r", encoding="utf-8") as file:
        for line in file:
            line = int(line.strip())
            if line not in hash:
                hash[line] = 1
            else: 
                hash[line] += 1

    return hash


def get_product(hash, reverse):
    sorted_hash = sorted(hash.items(), key=lambda x: x[1], reverse=reverse)

    i = 0
    result = 1
    for line, _ in sorted_hash:
        if i<3:
            result = result * line
            i += 1
        else:
            break

    return result


def main():
    hash = read_counts()
    print(get_product(hash, True))
    print(get_product(hash, False))


if __name__ == "__main__":
    main()