
def s_merge(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        s_merge(left_half)
        s_merge(right_half)

        i = j = k = 0

        while i < len(left_half) and j < len(right_half):
            if left_half[i] > right_half[j]:
                arr[k] = right_half[j]
                j += 1
            else:
                arr[k] = left_half[i]
                i += 1
            k += 1

        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1


arr = [2, 6, 3, 8, 4, 1, 1]
s_merge(arr)
i = 0
t = False
while i < len(arr):
    try:
        if arr[i] == arr[i + 1]:
            t = True
            break
        i += 1
    except IndexError:
        break


print(t)
