from collections import deque

def jumping_numbers(x):
    result = []
    queue = deque(range(10))

    while queue:
        num = queue.popleft()
        if num <= x:
            result.append(num)
            last_digit = num % 10
            if last_digit > 0:
                queue.append(num*10 + last_digit - 1)
            if last_digit < 9:
                queue.append(num*10 + last_digit + 1)
    return sorted(result)

if __name__ == "__main__":
    print(jumping_numbers(50))
