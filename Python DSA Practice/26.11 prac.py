import re


re.fullmatch(r'^[a-zA-Z]+$', "abc")

def rev_word_pre_punc(arr):
    arr_list = arr.split()
    new_list = []
    for ch in arr_list:
        temp = ""
        if re.fullmatch(r'^[a-zA-Z]+$', ch):
            temp = ch[::-1]
        else:
            temp = ch[:] + ch[-1]
        new_list.append(temp)

    return " ".join(new_list)

def keep_alphabets(arr):
    return re.sub(r"[0-9]","",arr)

def rotate_list(arr,k):
    res = arr[-k:] + arr[:-k]
    return res
#fail
def expand_string(arr):
    res= ""
    temp = ""
    for ch in arr:
        if re.fullmatch(r'\d',ch):
            for i in range(int(ch)):
                temp = temp + res[-1]
            res = res+temp
        else:
            res = res + ch

    return res
def flatten_list(arr):
    res = []
    for element in arr:
        if isinstance(element,list):
            res  = res + element
        else:
            res.append(element)
    for element in res:
        if isinstance(element, list):
            res = flatten_list(res)

    return res

new_list = [1,2,3,4,5,6]

squared_list = list(map(lambda x : x*x, new_list))

filterd_list = list(filter(lambda x: x%2==0, squared_list))

semi = ["10", "abc", "40", "22a"]

filtered_semi = list(filter(lambda x: re.fullmatch(r"[a-zA-Z]+", x), semi))

print(filtered_semi)