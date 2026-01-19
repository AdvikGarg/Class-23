student_data={'id1':
    {'name':['Advik'],
     'class':['7'],
     'subject':['english,science,maths']
    },
    'id2':
     {'name':['Abhiraj'],
     'class':['7'],
     'subject':['english,science,maths']
    },    
     'id3':
     {'name':['Advik'],
     'class':['7'],
     'subject':['english,science,maths']
    },    
     'id4':
     {'name':['Shobhit'],
     'class':['7'],
     'subject':['english,science,maths']
    },
     'id5':
     {'name':['Evaan'],
     'class':['7'],
     'subject':['english,science,maths']
    },        
}

result={}

for key,value in student_data.items():
    if value not in result.values():
        result[key] = value

print(result)
    