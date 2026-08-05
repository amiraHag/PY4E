import urllib.request, urllib.parse, urllib.error
from bs4 import BeautifulSoup
import ssl

# Ignore SSL certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE 

url = input('Enter - ')
html = urllib.request.urlopen(url, context=ctx).read()
soup = BeautifulSoup(html, 'html.parser')
# Retrieve all of the span tags
tags = soup('span')
sum = 0
count = 0
for tag in tags:
    # Look at the contents of a tag
    # print('Contents:', tag.contents[0])
    sum += int(tag.contents[0])
    count+=1
print('Count:', count)
print('Sum:', sum)  