import random
from translator_online.Dictionary.Edit_dictionary import load_dictionary
class Training():

    def __init__(self):
        self.file_path_dictionary = '../translator_online/Dictionary/En-Ru_dictionary.json'
        self.dictionary = None
        self.count_pairs = None
        self.is_training = False
        self.ready = 0
        self.max_show_now = 5
        self.el_in_big_group = 8

    # def finding_pair(show_now):
    #     attempt = 0
    #     while True:
    #         attempt += 1
    #         if attempt == 500:
    #             return None, None
    #         ind_key = random.randint(0,len(show_now[0])-1)
    #         ind_val = random.randint(0, len(show_now[1])-1)
    #         key = show_now[0][ind_key][0]
    #         val = show_now[1][ind_val][0]
    #         if dictionary[key] == val:
    #             print(key, val, attempt)
    #             return ind_key, ind_val


    def form_queue(self, len_dict):
        self.count_pairs = len_dict
        self.dictionary = load_dictionary(self.file_path_dictionary)
        dictionary_list = []
        for key, val in self.dictionary.items():
            dictionary_list.append([key, val])
        random.shuffle(dictionary_list)
        if len(dictionary_list) % self.el_in_big_group == 0:
            need_add = 0
        else:
            need_add = 1
        count_big_group = len(dictionary_list) // self.el_in_big_group + need_add

        self.key_list = []
        self.val_list = []
        for num_group in range(count_big_group):
            vrem_key_group = []
            vrem_val_group = []
            for num in range(self.el_in_big_group):
                if num_group * self.el_in_big_group + num < len(dictionary_list):
                    vrem_key_group.append(
                        [dictionary_list[num_group * self.el_in_big_group + num][0], num_group * self.el_in_big_group + num])
                    vrem_val_group.append(
                        [dictionary_list[num_group * self.el_in_big_group + num][1], num_group * self.el_in_big_group + num])
            random.shuffle(vrem_key_group)
            random.shuffle(vrem_val_group)
            self.key_list.extend(vrem_key_group)
            self.val_list.extend(vrem_val_group)

    def first_show(self):
        self.is_training = True
        self.show_now = [[],[]]

        for i in range(min(self.max_show_now, len(self.key_list))):
            self.show_now[0].append(self.key_list[0])
            del self.key_list[0]
            self.show_now[1].append(self.val_list[0])
            del self.val_list[0]

        if len(self.key_list) < self.max_show_now:
            for i in range(len(self.key_list), self.max_show_now):
                self.show_now[0].append(['', (10-i)*10-1])
                self.show_now[1].append(['', (10-i)*10-2])


    def display_new_pair(self, del_ind):
        self.ready += 1
        change_ind_key = None
        change_ind_val = None
        for ind_key in range(self.max_show_now):
            if self.show_now[0][ind_key][1] == del_ind:
                change_ind_key = ind_key
                break
        for ind_val in range(self.max_show_now):
            if self.show_now[1][ind_val][1] == del_ind:
                change_ind_val = ind_val
                break

        if (change_ind_key != None) & (change_ind_val != None):
            if (len(self.key_list) > 0) & (len(self.val_list) > 0):
                self.show_now[0][change_ind_key] = self.key_list[0]
                del self.key_list[0]
                self.show_now[1][change_ind_val] = self.val_list[0]
                del self.val_list[0]
            else:
                self.show_now[0][change_ind_key] = ['', -1]
                self.show_now[1][change_ind_val] = ['', -2]



# if len(key_list) < max_show_now:
#
# print('\n\nSTART')
# for i in range(len(dictionary)):
#     print()
#     print(show_now)
#     ind_key, ind_val = finding_pair(show_now)
#     if ind_key == None:
#         break
#     if len(key_list) > 0:
#         show_now[0][ind_key] = key_list[0]
#         show_now[1][ind_val] = val_list[0]
#         del key_list[0]
#         del val_list[0]
#     else:
#         del show_now[0][ind_key]
#         del show_now[1][ind_val]
# print(show_now)

