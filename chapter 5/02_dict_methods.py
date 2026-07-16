a = {
"key": "value",
"harry": "code",
"marks": "100",
"list": [1, 2, 9]
}

print(a.items())        #prints all the items in the dictionary as (key, value) pairs       
print(a.keys())               #prints all the keys in the dictionary
print(a.values())             #prints all the values in the dictionary  
a.update({"Rohan": 67})   #updates the dictionary by adding new (key, value) pair
print(a)                  #prints the updated dictionary

print(a.get("harry"))        #prints the value corresponding to the key "harry"
print(a.get("unknown key"))   #prints 'None' as the key is not present in the dictionary
print(a.get("larry"))   #prints the value corresponding to the key "larry"