import os
from operator import itemgetter


input_file = open("input")
ids_as_string = input_file.read()
ids = [id.strip() for id in ids_as_string.split('\n')]
ids.remove("")

ids_appear_dict: dict = {}

for id in ids:
    if id in ids_appear_dict:
        ids_appear_dict[id] += 1
    else:
        ids_appear_dict[id] = 1

def get_ids_with_function(func: function):
    resulting_number = 1
    for i in range(3):
        top_id = func(ids_appear_dict, key=ids_appear_dict.get)
        ids_appear_dict.pop(top_id)
        resulting_number *= int(top_id)
    return resulting_number
        
result_of_top_3_ids = get_ids_with_function(max)
result_of_min_3_ids = get_ids_with_function(min)

print("Product of highest 3 id's", result_of_top_3_ids)
print("Product of lowest 3 id's", result_of_min_3_ids)
