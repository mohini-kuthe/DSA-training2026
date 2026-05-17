# Example 1: Take input as key-value pair and display output  
mydict = {  
  "name": "prashant",  
  "professional": "developer",  
  "empid": 1001   
}  
print("Example 1 Output:", mydict)  
print(type(mydict))  
  
# Output:  
# {'name': 'prashant', 'professional': 'developer', 'empid': 1001}  
# <class 'dict'>  
  
# Example 2: Take input as key and display the value  
mydict = {  
  101: "prashant",  
  102: "ashish",  
  "103": "mohini",  
  "104": "trivani",  
  101: "ashish",  
  104: "ashish"  
}  
a = mydict[102]  
print("Example 2 Output:", a)  
  
# Output:  
# ashish  
  
# Example 3: Change values with the help of keys  
mydict[102] = "peter"  
print("Example 3 Output:", mydict)  
  
# Output:  
# {101: 'ashish', 102: 'peter', '103': 'mohini', '104': 'trivani', 104: 'ashish'}  
  
# Example 4: Print only keys using a loop  
for x in mydict:  
     print("Example 4 Output:", x)  
  
# Output:  
# 101  
# 102  
# 103  
# 104  
# 104  
  
# Example 5: Print only values using values() function  
for x in mydict.values():  
     print("Example 5 Output:", x)  
  
# Output:  
# ashish  
# ashish  
# mohini  
# trivani  
# ashish  
  
# Example 6: Print keys and values using items() function  
for x, y in mydict.items():  
    print("Example 6 Output:", x, y)  
  
# Output:  
# 101   ashish  
# 102  ashish  
# 103  mohini  
# 104  trivani  
# 104  ashish  
  
# Example 7: Add a new key-value pair  
mydict["mobile_no"] = 4646463738  
print("Example 7 Output:", mydict)  
  
# Output:  
# {101: 'ashish', 102: 'ashish', '103': 'mohini', '104': 'trivani', 104: 'ashish', 'mobile_no': 4646463738}  
  
# Example 8: Remove key-value pair using pop() function  
mydict.pop(101)  
print("Example 8 Output:", mydict)  
  
# Output:  
# {'professional': 'developer', 'empid': 1001}  
  
# Example 9: Create a clone of the dictionary  
newdict = mydict.copy()  
print("Example 9 Output:", newdict)  
  
# Output:  
# {'name': 'prashant', 'professional': 'developer', 'empid': 1001} 
