students = {"Alice":78,"Bob":65,"Carol":82,"David":59}
 
#Get:Access a certain value in the set and does not print an error if the value is not found in the dictionary
Bob_marks = students.get("Bob")
print(Bob_marks)

#keys:returns all keys (all students name)in the dictionary
student_names = students.keys()
print(student_names)


#Values:returns all values(marks)in the dictionary
student_marks = students.values()
print(student_marks)


#items:returns all key value pairs in the dictionary
student_items = students.items()
print(student_items)


#update:updates the dictionary by adding or changing key-value pairs
students.update({"Eve": 74})
print(students)


#pop: removes a key value pair using the key
remove_student = students.pop("David")
print(remove_student)









