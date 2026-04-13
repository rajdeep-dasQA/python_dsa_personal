'''Write a function that removes all digits from a string without using regex.'''
def remove_digit(arr):
    def is_int(ch):
        try:
            int(ch)
            return True
        except Exception:
            return False

    for ch in arr:
        if is_int(ch):
            arr = arr.replace(ch,"")

    return arr
#print(remove_digit('6969a5b2c123'))

'''Given a list of strings, return a new list containing only the strings with length > 5.'''

def string_returner(arr):
    return list(filter(lambda x: len(x)>5, arr))

#print(string_returner(["addggs","a","wwwerve","aaa"]))

'''Reverse a string without using slicing ([::-1])'''
def str_rev(arr):
    res=""
    for ch in arr:
        res = ch + res
    return res
#print(str_rev("abh"))

'''Count how many times each character appears in a string (return a dictionary).'''
'''counter, done'''

'''Replace every vowel in a string with *.'''
import re
def replace_vowel(arr):
    for ch in arr:
        if re.fullmatch(r"[AEIOUaeiou]",ch):
            arr = arr.replace(ch,"")
    return arr

#print(replace_vowel("aeabbc"))

'''Write a function that checks if a string is a palindrome (case-insensitive).'''
def palin(arr):
    arr = arr.lower()
    if arr == arr[::-1]:
        return True
    else:
        return False

'''Write a function flatten(lst) that flattens a 2D list.'''
def list_flatter(arr):
    res = []
    for ch in arr:
        if isinstance(ch, list):
            res = res+ ch
        else:
            res.append(ch)
    for ch in res:
        if isinstance(ch, list):
            res = list_flatter(res)

    return res

#print(list_flatter([1,2,3,[1,2,[3,4,5,6,[2,3]]]]))

'''Implement your own version of max() without using the built-in function.'''
def custom_max(arr):
    current_max = 0
    for ch in arr:
        if ch > current_max:
            current_max = ch
    return current_max

#print(custom_max([1,2,3,6,5]))

'''Extract all email addresses from a paragraph using regex.'''
def extract_email(para):
    ''''''

'''Validate if a string is a valid mobile number (10 digits, cannot start with 0).'''
def num_checker(arr):
    ''''''
    if int(arr[0])== 0:
        return False
    elif len(arr) !=0:
        return False
    else:
        return True

'''Convert a dictionary to a list of tuples sorted by value descending.'''
def tuple_maker(dictt):
    def reverse_lookup(arr, value):
        for k,v in arr.items():
            if v==value:
                return k

    values = sorted(dictt.values(), reverse= True)
    result = []
    for value in values:
        key = reverse_lookup(dictt, value)
        result.append((key,  value))

    return result

'''print(tuple_maker({
    "apple": 10,
    "banana": 25,
    "orange": 15,
    "grapes": 5
}))'''

'''Given a tuple of numbers, count how many items are even. -list'''

'''Merge two dictionaries; if a key repeats, add the values.'''

def dict_merger(dic1,dic2):
    ''''''