def merge_list_to_dict(list1, list2):
    merged_list = zip(list1, list2)
    merged_list = dict(merged_list)
    return merged_list


my_list1 = ['gaga', 111111, 'hoho']
my_list2 = ['gauu', 22222, 'sdfd']

print(merge_list_to_dict(my_list1, my_list2))
