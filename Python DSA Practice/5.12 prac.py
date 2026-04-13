'''statistics module'''
import statistics
import re
lis = [1,12,34,12,112]

#print(statistics.mean(lis))

def extract_words(arr):
    ''''''
    temp = arr.split()
    res = []
    for elm in temp:
        if re.search(r"[0-9]",elm):
            res.append(elm)
    return res

#print(extract_words("My order numbers are A12, box3, and test55ok but not abc."))

def dict_filter(dicts):
    def reverse_lookup(dic,value):
        for k,v in dic.items():
            if v==value:
                return k
    res = {}
    avg_value = statistics.mean(dicts.values())

    filtered_values = list(filter(lambda x: x>avg_value, dicts.values()))
    for value in filtered_values:
        key = reverse_lookup(dicts, value)
        res.setdefault(key,value)

    return res

def reverse_lookup(dic,value):
    for k,v in dic.items():
        if v==value:
            return k
#print(dict_filter({"pen": 10, "book": 40, "bag": 50, "pencil": 5}))

def sort_string_length(arr):
    key_groups = dict(sorted(dict(arr).items(), key = lambda x : len(x[0]) ))
    current_len = 0

    return key_groups




print(sort_string_length([("apple", 5), ("pear", 7), ("kiwi", 3), ("grape", 8)]))