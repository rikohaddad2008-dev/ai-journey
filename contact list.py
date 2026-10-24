dictionary={'rakan':1,'sanad':2,'natalie':3}
def add(name,num):
    name=str(name)
    num=str(num)
    name=name.strip().lower()
    dictionary.update({name:num})
    print('has been added')
def view():
    print(dictionary)
def search(name):
    name=str(name)
    name=name.strip().lower()
    if name not in dictionary:
        print('name is not in contact')
    else:
        num=dictionary[name]
        print(num)
def delete(name):
 name=str(name)
 name=name.strip().lower()
 if name not in dictionary:
        print('name is not in contact')
 else :
     dictionary.pop(name)
     print('contact has been deleted')


      
add('amjad',4)
view()
search('sanad')
delete('amjad')
view()







