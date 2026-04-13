import re
def remove_alpha_numeric(arr):
    return filter(lambda x : re.fullmatch(r"[a-zA-Z0-9]+", x),arr)

print(''.join(list(remove_alpha_numeric("Hello@123!"))))

