import xml.etree.ElementTree as ET


data = '''<data>
<countries>
<country name="Liechtenstein">
<rank>1</rank>
<year>2008</year>
</country>
<country name="Singapore">
<rank>2</rank>
<year>2010</year>
</country>
</countries>
</data>'''


tree = ET.fromstring(data)
countriesLst = tree.findall('countries/country')
for country in countriesLst:
    print('Country:', country.get('name'))
    print('Rank:', country.find('rank').text)
    print('Year:', country.find('year').text)

