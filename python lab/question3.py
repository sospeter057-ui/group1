languages={"Python","Java","javascript","C++","C"}
#Add:adds a new element to the set
languages.add("PHP")
print(languages)

#Remove:removes a specified element from the set
languages.remove("Java")
print(languages)

#Discard:Removes a specified element from the set and if there is no that specific element it does not print error
languages.discard("swift")
print(languages)

#Create another set for set operations 
ex_languages={"Python","C#","Swift"}

#Union:Combines element from both sets without duplication
all_languages = languages.union(ex_languages)
print(all_languages)


#Intersectiom: returns element that are common in both set
langauges_intersection=languages.intersection(ex_languages)
print(langauges_intersection)


#Difference:returns element that are in the first set but not in the second set
language_difference=languages.difference(ex_languages)
print(language_difference)