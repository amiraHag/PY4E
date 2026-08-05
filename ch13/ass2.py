import urllib.request, urllib.parse, urllib.error    
import json, ssl


url = input('Enter location: ')

print('Retrieving', url)
uh = urllib.request.urlopen(url, context=ssl.create_default_context())
data = uh.read().decode()
print('Retrieved', len(data), 'characters')

try:
    js = json.loads(data)
except:
    js = None

if not js or 'comments' not in js :
    print('==== Failure To Retrieve ====')
    print(data)
   
comments = js['comments']
sum=0
for comment in comments:
    sum += int(comment['count'])

# print(json.dumps(js['comments'], indent=4))
print('User count:', len(js['comments']))
print('Sum:', sum)

