def find_redundant_parenthesis(expr):
    stack = []
    for char in expr:
        if char == ')':
            top = stack.pop()
            elements_inside = 0
            while top != '(':
                elements_inside += 1
                top = stack.pop()
            if elements_inside <= 1:
                return True
        else:
            stack.append(char)
    return False

if __name__ == "__main__":
    print(find_redundant_parenthesis("(a+(b))"))
