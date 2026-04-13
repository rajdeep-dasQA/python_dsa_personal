def extract_hash(arr):
    res = filter(lambda x : "#" in x, arr.split())
    return list(res)

#print(extract_hash("Learning #python and #regex in the #100DaysOfCode challenge!"))

import re
def vowel_digitor(arr):
    if re.search(r"[A-Za-z][0-9]", arr):
        return True
    else:
        return False

#print(vowel_digitor("a1gf1"))

def remove_non_alpha(arr):
    for ch in arr:
        if not re.match(r"[A-Za-z]",ch):
            arr = arr.replace(ch, "")
    return arr

#print(remove_non_alpha("py@th0n! 3.9"))

def flat_list(arr):
    res = []
    for ch in arr:
        if isinstance(ch, list):
            res = res + ch
        else:
            res.append(ch)

    for ch in res:
        if isinstance(ch, list):
            res = flat_list(res)
    return res

#print(flat_list([[1,2],[3,4],[5,[6,7]]]))

def list_rotation(arr,k):
    return arr[k:] + arr[:k]

#print(list_rotation([1,2,3,4,5],2))

def dic_to_tuple_list(dicti):
    return sorted(dicti.items(), key = lambda x: x[-1], reverse = True)

print(dic_to_tuple_list({'b': 2, 'a': 1, 'd': 4}))