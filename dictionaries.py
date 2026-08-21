Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dictionaries{}
a={'name':'singam','year':1987,'month':8}
print(a)
{'name': 'singam', 'year': 1987, 'month': 8}
type(a)
<class 'dict'>
b={'name','year','month'}
type(b)
<class 'set'>
a.keys()
dict_keys(['name', 'year', 'month'])
a.values()
dict_values(['singam', 1987, 8])
a.items()
dict_items([('name', 'singam'), ('year', 1987), ('month', 8)])
 a={'year':2026,'month:8}
    
SyntaxError: unexpected indent
a={'year':2026,'month:8}
   
SyntaxError: unterminated string literal (detected at line 1)
a={'year':2026,'month':8}
   
a.update({'date':20})
   
a
   
{'year': 2026, 'month': 8, 'date': 20}
a.update({'time':10},{'minute':6})
   
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.update({'time':10},{'minute':6})
TypeError: update expected at most 1 argument, got 2
a.update({'time':10,'minute':6})
   
a
   
{'year': 2026, 'month': 8, 'date': 20, 'time': 10, 'minute': 6}
#set default()
   
a={'name':'singam'}
   
a.setdefault('city':'kakinada')
   
SyntaxError: invalid syntax
a.setdefault('city','kakinada')
   
'kakinada'
a
   
{'name': 'singam', 'city': 'kakinada'}
 a.pop("kakinada")
   
SyntaxError: unexpected indent
a.pop("kakinada")
   
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    a.pop("kakinada")
KeyError: 'kakinada'
a.pop('city')
   
'kakinada'
a.popitem()
   
('name', 'singam')
a.clear()
   
a
   
{}
del a
   
a
   
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    a
NameError: name 'a' is not defined
 a={'idnos':[10:20:30],'names':['singam','singam2','singam3']
    
SyntaxError: unexpected indent
>>> a={'idnos':[10:20:30],'names':['singam','singam2','singam3']}
...     
SyntaxError: invalid syntax
>>> a={'idnos':[10,20,30],'names':['singam','singam2','singam3']}
...     
>>> a
...     
{'idnos': [10, 20, 30], 'names': ['singam', 'singam2', 'singam3']}
>>> type(a)
...     
<class 'dict'>
>>> a.items()
...     
dict_items([('idnos', [10, 20, 30]), ('names', ['singam', 'singam2', 'singam3'])])
>>> a.keys()
...     
dict_keys(['idnos', 'names'])
>>> a.values()
...     
dict_values([[10, 20, 30], ['singam', 'singam2', 'singam3']])
>>> a={"name":"singam","year":2026,"name":"singam"}
...     
>>> a
...     
{'name': 'singam', 'year': 2026}
>>> a={"name":"singam","year":2026,"name":"singam2"}
...     
>>> a
...     
{'name': 'singam2', 'year': 2026}
>>> a={"name1":"singam","year":2026,"name2":"singam"}
...     
>>> a
...     
{'name1': 'singam', 'year': 2026, 'name2': 'singam'}
