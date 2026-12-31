a=[1,2,3,4,5,5.5,"python"]
print(type(a))
print(a[0])  # Indexing
print(a[-1]) # negative indexing
print(a[1:5]) # slicing
a[1]= "java" # replaces the value at index 1
print(a)
a.append("c++") # adds the value at the end of the list
print(a)
a.insert(2,"c#") # adds the value at the specified index
print(a)
a.remove(5.5) # removes the value from the list
print(a)
a.pop() # removes the last value from the list
print(a)
print(len(a)) # returns the length of the list


