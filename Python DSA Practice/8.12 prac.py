'''Sort Words by Length (Tie → Descending Lexicographically) - Failed'''
import string
def sort_lexi(arr):
    temp_list = sorted(arr, key = len, reverse = True)
    lookup, value = {}, 0
    for char in string.ascii_lowercase:
        lookup.setdefault(char, value)
        value += 1
    def fetch_lex_value(arr):
        res = 0
        for ch in arr:
            res = res + lookup.get(ch)
        return res

    for idx, current in enumerate(arr):
        for jdx, other in enumerate(arr):
            if len(current) == len(other):
                if fetch_lex_value(current) > fetch_lex_value(other):
                    temp_list[idx], temp_list[jdx] =temp_list[jdx], temp_list[idx]

    print(temp_list)

'''Rotate List Right by K'''
def rotate(arr,k):
    print(arr[k:] + arr[:k])

'''second_highest'''
def sec_high(arr):
    temp = sorted(arr)
    highest = max(temp)
    temp = [x for x in temp if x!=highest]
    return max(temp) if temp else "NA"

print(sec_high([10, 20, 4, 20, 8]))