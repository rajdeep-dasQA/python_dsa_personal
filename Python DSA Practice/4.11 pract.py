#largest substr
from typing import List


def largest_substr(arr):
    current_largest = ""
    substr_list = []
    for ch in arr:
        if ch not in current_largest:
            current_largest = current_largest+ch
        else:
            substr_list.append(current_largest)
            current_largest = ch
        substr_list.append(current_largest)

    return max(list(set(substr_list)), key=len)

#print(largest_substr("abcdebcbcabcdefgh"))




def smallest_in_a_list(length,arr):
    current_sum = sum(arr[:length])
    min_sum = current_sum

    for i in range(length,len(arr)):
        current_sum = current_sum + arr[i] - arr[i-length]
        min_sum = min(current_sum, min_sum)
    return min_sum

#print(smallest_in_a_list(3,[1,2,3,4,5,5,5,6,99,1,1,1,1]))

def custom_counter(arr):
    res = {}
    for ch in arr:
        if ch not in res.keys():
            res.setdefault(ch,1)
        else:
            res[ch] = res[ch]+1
    for k,v in res.items():
        if v==max(res.values()):
            return k

#print(custom_counter("aaabbbccc"))

def reverse_custom(reverse_order, listt):
    lis1= listt[0:reverse_order]
    list2  = listt[reverse_order:]

    result = lis1[::-1] +list2

    return result

def second_occur(arr, target):
    count = 0
    for i in range(len(arr)):
        if arr[i] ==target:
            count+=1
        if count== 2:
            return i
        elif(count<2):
            return False
#print(second_occur([1,2,3,2,4,2],4))


def rotate_list(lis,index):
    print(lis[index+1:]+ lis[:index+1])

def square_odds(lis):
    output = []
    for element in lis:
        if element%2!=0:
            output.append(element*element)
    return output

'''Dict – Reverse a dict: value → list of keys

Input:
{"a":1, "b":2, "c":1}
Output:
{1:["a","c"], 2:["b"]}
'''

def reverse_dict(dic):
    result = {}
    for k,v in dic.items():
        if v not in result.keys():
            result.setdefault(v,k)
        else:
            result[v] = list(result[v])
            result[v].append(k)
    return result

#print(reverse_dict({"a":1, "b":2, "c":1}))

'''
Set – Find elements that are in A or B but not both

(Symmetric difference)

Input:
A = {1,2,3}, B = {2,3,4}
Output: {1,4}
'''

def flatten_nest(lis):
    result = []
    for element in lis:
        if isinstance(element,list):
            result.extend(element)
        else:
            result.append(element)

    for element in result:
        if isinstance(element,list):
            result = flatten_nest(result)

    return result

print(flatten_nest([1, [2,3,[4,5,[1,2]]], 4, [5,6]]))

def dict_iter(dict):
    for k,v in dict.items():
        if v== max(dict.values()):
            return k

#print(dict_iter({"x": 100, "y": 250, "z": 3000}))

maths = {"Raj","Asha","Tom","Ken"}
physics = {"Tom","Ken","Mia"}
chem = {"Ken","Tom","Virat"}

def find_common(set1,set2,set3):
    student_list = set1 | set2 |set3

    for student in list(student_list):
        if student in set1 and student in set2 and student in set3:
            print(student)

find_common(maths,physics,chem )

