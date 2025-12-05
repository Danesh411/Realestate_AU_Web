from DrissionPage import ChromiumPage

b = ChromiumPage()

t = b.latest_tab

t.get('https://www.realestate.com.au/property-apartment-nsw-mays+hill-147127840')

sb = t.html

with open("demo_drission.html","w",encoding="utf-8") as e:
    e.write(sb)