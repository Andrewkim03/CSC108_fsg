list = [6, 5 ,7, 3, 2, 1]
def selection_sort(lst: list) -> None:
    """Sort <lst> in ascending order in place using selection sort."""
    n = len(lst)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if lst[j] < lst[min_idx]:
                min_idx = j
        if min_idx != i:
            lst[i], lst[min_idx] = lst[min_idx], lst[i]

def insertion_sort(lst: list) -> None:
    """Sort <lst> in ascending order in place using insertion sort."""
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and lst[j] > key:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key

def bubble_sort(lst: list) -> None:
    """Sort <lst> in ascending order in place using bubble sort."""
    n = len(lst)
    for i in range(n - 1):
        swapped = False
        for j in range(0, n - 1 - i):
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
                swapped = True
        if not swapped:
            break