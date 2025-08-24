def max_histogram_area(heights):
    stack = []
    max_area = 0
    heights.append(0)
    i = 0
    while i < len(heights):
        if not stack or heights[i] > heights[stack[-1]]:
            stack.append(i)
            i += 1
        else:
            top = stack.pop()
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, heights[top] * width)
    return max_area

if __name__ == "__main__":
    print(max_histogram_area([2,1,5,6,2,3]))
