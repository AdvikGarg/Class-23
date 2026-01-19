test_dict={'Codingal':2, 'is':2, 'best':2, 'for':2, 'coding':1}

a=2

res=0
for key in test_dict:
    if test_dict[key] == a:
        res+=1

print('The Frequency of the a is: ',res)        