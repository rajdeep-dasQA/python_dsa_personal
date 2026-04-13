from collections import Counter
import copy
def find_missing(lis):
    for i in range(1,len(lis)):
        print(i)
        if i not in lis:
            print(str(i) + "hehe")

def palin(stri):
    if stri[::-1] == stri:
        return True
    else:
        return False

lis = ["flower","flow","flight"]

def sum_target(target,lis):
    result = []
    for num in range(len(lis)):
        temp = lis.copy()
        temp.pop(num)
        for num2 in temp:
            if num + num2 == target:
                result.append([num,num2])
    return result

def move_negative(lis):
    return sorted(set(lis))

def no_repeat(strii):
    for ch in strii:
        temp = strii
        temp =  temp.replace(ch,"")
        if len(strii) - len(temp) == 1:
            return ch
    return None
lis = [1,3,2,3,4,3,2]
lis2 = [1,3,2,3,4,3,2]

def count_list(lis):
    count = Counter(lis)
    max_value = max(count.values())
    for k,v in count.items():
        if v == max_value:
            return k
    return None

def longest_substr(strii):
   for right, ch in enumerate(strii):
       print(right,ch)

dict = {}
for i,j in zip(lis,lis2):
    dict.setdefault(i,j)

def digital_sum(num):
    strii = str(num)
    digitalsum= 0
    for char in strii:
        digitalsum = digitalsum + int(char)
    while(len(str(digitalsum))) > 1:
        digitalsum = digital_sum(digitalsum)
    return digitalsum

def armstrongg(num):
    result = 0
    for char in str(num):
        result = result+ int(char)**len(str(num))
    return result

#longest_substr("ABCDEFAEIOUSSS")
#print(armstrongg(153))
'''LEARN SLIDING WINDOW'''

def large_substr(arr):
    sub_list = []
    temp_length, temp_subarr = 0,""
    for ch in arr:
        if ch not in temp_subarr:
            temp_subarr = temp_subarr + ch
            temp_length +=1
        else:
            sub_list.append(temp_subarr)
            temp_subarr = ch
            temp_length = 0
        sub_list.append(temp_subarr)
    return max(list(set(sub_list)), key=len)

lis2 = [1,3,2,3,4,3,2]
def largest_in_a_list(length,arr):
    current_max,highest_max = 0,0
    for left_index,i in enumerate(range(length, len(arr))):
        current_max = sum(arr[left_index:i])
        if current_max > highest_max:
            highest_max = current_max
    return highest_max
#print(largest_in_a_list(2,lis2))


def count_again(arr):
    dic = {}
    for ch in arr:
        dic.setdefault(ch,0)

    for ch in arr:
        dic[ch] = dic.get(ch,0) +1

    max_value = max(dic.values())

    #reverse lookup
    '''for k,v in dic.items():
        if v==max_value:
            return k
    return None'''

    max_key = max(dic, key=dic.get)
    return max_key

def rev_alternate(arr):
    list = arr.split()
    result = ""
    for i in range(0,len(list)):
        if i%2!=0:
            list[i] = list[i][::-1]

    return " ".join(list)
lis1 = [1,3,2,3,4,3,2]
lis2 = [1,3,2,3,4,3,2]

lis3 = map(lambda x : x*3, lis2)
print(list(lis3))

def merge_sorted_lists(lis1,lis2):
    res = []
    for element1,element2 in zip(lis1,lis2):
        res.append(element1)
        res.append(element2)

    return res

def anagram(arr1,arr2):
    result = False
    for ch in arr1:
        if ch in arr2:
            result = True
        else:
            return False
    if(len(arr1)!=len(arr2)):
        return False
    return result

def flatten_list(arr):
    res= []
    for ch in arr:
        if isinstance(ch,list):
            res.extend(ch)
        else:
            res.append(ch)
    for ch in res:
        if isinstance(ch,list):
            flatten_list(res)

    return res
print(flatten_list([0,1,2,[3,4],5,6]))

"""Implementation of map and filter"""
"""Get all the broken images of a page >> naturalwidth=0, lambda, filter"""
