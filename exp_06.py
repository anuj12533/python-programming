# user=input("enter the srting to check the repeated character ")
# dict={}
# for i in user:
#     keys=dict.keys()
#     if i in dict:
#         dict[i]+=1
#     else:
#         dict[i]=1
# print(dict)




data = "Anuj - 16-08-2003"

parts = data.split("-")
name = parts[0]
Birthday = "-".join(parts[1:])
Birthday_dict = {}
Birthday_dict[name] = Birthday
print("Birthday dictionary")
print(Birthday_dict)
