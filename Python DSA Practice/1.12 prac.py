import re
'''Write a function that takes a list of numbers and returns a new list containing only the even numbers.'''

def lis_returner(arr):
    res = filter(lambda x: x%2==0, arr)
    return list(res)
#print(lis_returner([1,2,3,4,5,6,7,8,9]))

'''Given a string, return a new string with all vowels removed.'''
def remove_vowels(arr):
    def is_vowel(ch):
        if re.fullmatch(r"[aeiouAEIOU]",ch):
            return True
        else:
            return False

    for ch in arr:
        if is_vowel(ch):
            arr = arr.replace(ch,'')
    return arr

#print(remove_vowels('aeippo'))

'''Reverse the order of words in a sentence without reversing the characters.'''
def word_reverser(sen):
    return " ".join(sen.split()[::-1])

#print(word_reverser("Hello I am Free"))

'''Given a list, remove duplicates without set'''
def remove_dupl(arr):
    res = []
    for elm in arr:
        if elm not in res:
            res.append(elm)
    return res

def second_largest(lis):
    res = sorted(lis)
    return res[-2]
#print(second_largest([1,2,3,9,8,7,5,4,4,5,6,7]))

'''Count the frequency of each character in a string and return a dictionary.'''
from collections import Counter
def count_using_counter(arr):
    count = Counter(arr)
    return count

def count_without_counter(arr):
    res = {}
    for  ch in arr:
        if ch not in res.keys():
            res.setdefault(ch,1)
        else:
            res[ch] = res[ch]  + 1
    return res
#print(count_without_counter('aabbbciid'))
'''Merge two dictionaries and sum the values of common keys.'''

employees = {
    "Alice": 85000,
    "Bob": 72000,
    "Charlie": 95000,
    "Diana": 64000,
    "Ethan": 110000,
    "Fiona": 78000,
    "George": 68000,
    "Hannah": 102000,
    "Ian": 58000,
    "Julia": 99000,
    "Kevin": 54000,
    "Lara": 120000,
    "Mike": 88000,
    "Nina": 73000,
    "Oscar": 115000,
    "Priya": 90000,
    "Quinn": 76000,
    "Ravi": 105000,
    "Sara": 66000,
    "Tom": 97000
}

def layoff_list(arr, value):
    sorted_salaries =  sorted(arr.values(), reverse=True)
    layoff_sal = sorted_salaries[:value]
    layoff_names = []

    for sal,k,v in zip(layoff_sal,arr.items()):
        if sal == v:
            layoff_names.append(k)

    return layoff_names

#print(layoff_list(employees,1))

