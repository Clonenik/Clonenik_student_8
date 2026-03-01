import random
def main():
    arr = GA(100)
    sorted_arr = MS(arr)
    print(sorted_arr)

def MS(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = MS(arr[:mid])
    right = MS(arr[mid:])
    return merge(left, right)


def GA(n):
    return [random.randint(0, 1000) for _ in range(n)]

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

if __name__ == "__main__":
    main()