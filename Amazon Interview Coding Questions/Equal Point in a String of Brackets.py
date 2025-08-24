def equal_point(brackets):
    open_count = 0
    for i, ch in enumerate(brackets):
        if ch == "(":
            open_count += 1
        else:
            open_count -= 1
        if open_count == 0:
            return i + 1
    return -1

if __name__ == "__main__":
    print(equal_point("(()())"))
