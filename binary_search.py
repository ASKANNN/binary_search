#       0  1  2  3  4  5   6   7   8   9
lst1 = [2, 3, 5, 5, 5, 7, 11, 13, 17, 19]


def binary_search_2(lst, value):
    left = 0
    right = len(lst) - 1

    res = len(lst)

    while left <= right:
        mid = (left + right) // 2

        if lst[mid] >= value:
            res = mid
            right = mid - 1
        else:
            left = mid + 1

    if res < len(lst) and lst[res] == value:
        return res

    return -res - 1


print(binary_search_2(lst1, -26))
print(binary_search_2(lst1, 5))
