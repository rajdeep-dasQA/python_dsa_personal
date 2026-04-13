"""sliding window practice"""
'''Fixed: find the largest sum of a given sub list from a list'''

def sum_finder(length,listi):
    current_sum = highest_sum = sum(listi[:length])

    for i in range(length, len(listi)):
        ''''''
        current_sum = current_sum + listi[i] - listi[i-length]
        if current_sum > highest_sum:
            highest_sum = current_sum

    return highest_sum

listt = [1,2,1,2,33,1,3,1,3,5,7,92]

print(sum_finder(2,listt))

'''Dynamic: Find a consecutive subarray'''

def array_finder(array):
    all_subarr = []
    current_subarr = ""

    for ch in array:
        if ch not in current_subarr:
            current_subarr = current_subarr + ch
        else:
            all_subarr.append(current_subarr)
            current_subarr = ch
    all_subarr.append(current_subarr)
    return all_subarr

def parenthesis_checker(arr):
    for ch in arr:
        if ch == "(":
            arr.replace(")","")
        elif ch == "{":
            arr.replace("}","")
        elif ch == "[":
            arr.replace("]","")

    if arr.__contains__(")"or "}" or "]"):
        return False
    else:
        return True


print(parenthesis_checker('abcabcdefghiiii('))




