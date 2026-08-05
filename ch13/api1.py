import urllib.request, urllib.parse, urllib.error
import json, http, ssl

serviceurl = 'http://py4e-data.dr-chuck.net/opengeo?'

while True:
    address = input('Enter location: ')
    if len(address) < 1: break

    url = serviceurl + urllib.parse.urlencode({'address': address})
    print('Retrieving', url)
    uh = urllib.request.urlopen(url, context=ssl.create_default_context())
    data = uh.read().decode()
    print('Retrieved', len(data), 'characters')

    try:
        js = json.loads(data)
    except:
        js = None

    if not js or 'status' not in js or js['status'] != 'OK':
        print('==== Failure To Retrieve ====')
        print(data)
        continue

    lat = js['features'][0]['properties']['lat']
    lng = js['features'][0]['properties']['lng']
    print('lat', lat, 'lng', lng)



