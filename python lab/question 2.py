countries=("Kenya","Uganda","Angola","Egypt","China")
#Indexing:Accessing a file from the tupple using its indexing position
country_two= countries[1]
print(country_two)

#Slicing:Accesing range of items from the tupple
print(countries[1:3])

#Count:counts how many times a specific value appears in the tupple
count_uganda = countries.count(["Uganda"])
print(count_uganda)


#Index:finds a specified position of an object
index_Uganda = countries.index("Uganda")
print(index_Uganda)

