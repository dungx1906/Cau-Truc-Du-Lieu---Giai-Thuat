count = 0


def largest_old(transactions):
    global count
    count += 1
    if len(transactions) == 1:
        return transactions[0]
    if transactions[0] > largest_old(transactions[1:]):
        return transactions[0]
    return largest_old(transactions[1:])


if __name__ == "__main__":
    for n in (10, 15, 20):
        count = 0
        largest_old(list(range(1, n + 1)))
        print(f"n={n}: {count} lời gọi")
