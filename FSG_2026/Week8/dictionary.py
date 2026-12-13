def combine(d1: dict[int, list[int]], d2: dict[int, list[int]]) -> dict[int, int]:
    """Return the dictionary where each key is a key that is in both <d1> and <d2>.
    The value associated with each key in the new dictionary is the sum of all the
    integers associated with that key in <d1> and <d2>.

    >>> combine({1: [2], 4: [5, 6]}, {4: [8]})
    {4: 19}
    """
    result = {}
    for key in d1.keys():
        if key in d2.keys():
            result[key] = sum(d1[key]) + sum(d2[key])
    return result

print(combine({1: [2], 4: [5, 6]}, {4: [8]}))