import sys

value = int(input("Enter value : "))

print("Data type : ",type(value))
print("memory adress : ",id(value))
print("size in bytes : ",sys.getsizeof(value))