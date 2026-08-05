import json

data = '''[
{"id": "001",
  "x" : "2",
  "name" : "Chuck"},
{"id": "009",
  "x" : "7",
  "name" : "Bob"},
{"id": "007",
  "x" : "2",
  "name" : "Alice"}
]'''

data = json.loads(data)
print('User count:', len(data))

for item in data:
    print('Name:', item['name'])
    print('Id:', item['id'])
    print('X:', item['x']) 