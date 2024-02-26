import random
from translator_online.Dictionary.Edit_dictionary import load_dictionary

def finding_pair(show_now):
    attempt = 0
    while True:
        attempt += 1
        if attempt == 500:
            return None, None
        ind_key = random.randint(0,len(show_now[0])-1)
        ind_val = random.randint(0, len(show_now[1])-1)
        key = show_now[0][ind_key]
        val = show_now[1][ind_val]
        if dictionary[key] == val:
            print(key, val, attempt)
            return ind_key, ind_val



file_path_dictionary = '../translator_online/Dictionary/En-Ru_dictionary.json'
dictionary = load_dictionary(file_path_dictionary)
dictionary_list = []
for key, val in dictionary.items():
    dictionary_list.append([key, val])
print(dictionary_list)
random.shuffle(dictionary_list)
print(dictionary_list)
dict_list_groups_of_8 = []
big_group = 8
if len(dictionary_list)%big_group == 0:
    need_add = 0
else:
    need_add = 1
count_big_group = len(dictionary_list)//big_group + need_add
print(len(dictionary_list), count_big_group)
for i in range(count_big_group):
    vrem_key = []
    vrem_val = []
    for j in range(big_group):
        if i*big_group + j < len(dictionary_list):
            vrem_key.append(dictionary_list[i * big_group + j][0])
            vrem_val.append(dictionary_list[i * big_group + j][1])
    random.shuffle(vrem_key)
    random.shuffle(vrem_val)
    dict_list_groups_of_8.append([vrem_key, vrem_val])

print(dict_list_groups_of_8)
key_list = []
val_list = []
for i in dict_list_groups_of_8:
    key_list.extend(i[0])
    val_list.extend(i[1])

print()
print(key_list)
print(val_list)

show_now = [[],[]]
max_show_now = 5
for i in  range(max_show_now):
    show_now[0].append(key_list[0])
    del key_list[0]
    show_now[1].append(val_list[0])
    del val_list[0]

print('\n\nSTART')
for i in range(len(dictionary)):
    print()
    print(show_now)
    ind_key, ind_val = finding_pair(show_now)
    if ind_key == None:
        break
    if len(key_list) > 0:
        show_now[0][ind_key] = key_list[0]
        show_now[1][ind_val] = val_list[0]
        del key_list[0]
        del val_list[0]
    else:
        del show_now[0][ind_key]
        del show_now[1][ind_val]
print(show_now)

