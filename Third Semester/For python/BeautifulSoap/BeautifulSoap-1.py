from bs4 import BeautifulSoup

html = """
<html>
<body>
<h1>Python Course</h1>
<div class = "student">
<p id = "s1">Ravi</p>
<p id = "s2">Ramesh</p>
<p id = "s3">Suresh</p>
</div>
<a href = "https://example.com">Visit Website</a>

<h2>Courses</h2>
<p>Python</p>
<p>Java</p>
</body>
</html>
"""


soup = BeautifulSoup(html, 'html.parser')
print("1. BeautifulSoup : ")
print(soup.title)

print("\n2. find():")
print(soup.find("h1").get_text())

print("\n3. find_all():")
for p in soup.find_all("p"):
    print(p.get_text())

print("\n4. select():")
for p in soup.select("p"):
    print(p.get_text())

print("\n5. select_one():")
print(soup.select_one("#s2").get_text())

print("\n 6. get-text():")
print(soup.find("div").get_text(" ", strip = True))

print("\n7. get_text()")
print(soup.find("a").get("href"))

print("\n8. Prettify():")
print(soup.prettify())

print("\n9. find_next():")
print(soup.find("p", id="s2").find_next_sibling("p").get_text())

print("\n10. find_previous():")
print(soup.find("p", id="s3").find_previous_sibling("p").get_text())