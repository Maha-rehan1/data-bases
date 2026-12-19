import numpy as np 
datatype = [('name' , 'S15') , ('class', int) , ('height', float)]
studentdetails = [('james' , 5, 48.5), ('nail', 6, 52.5), ('paul', 5, 41.20), ('pit', 6, 78.9)]

students = np.array(studentdetails, dtype=datatype)
print('original array: ')
print(students)
print('sort by height:')
print(np.sort(students, order='height'))
