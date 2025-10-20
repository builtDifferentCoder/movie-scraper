from bs4 import BeautifulSoup
import requests

res = requests.get("https://news.ycombinator.com/news")

content = res.text

soup = BeautifulSoup(content, "html.parser")

article_span = soup.find_all("span", class_="titleline")
articles_list = []
articles_link = []
for item in article_span:
    a_tag = item.find("a")
    article_title = a_tag.text
    article_link = a_tag.get("href")
    articles_list.append(article_title)
    articles_link.append(article_link)

scores = [int(item.text.split()[0]) for item in soup.find_all(name="span",
                                                              class_="score")]

max_score = max(scores)
index = scores.index(max_score)
print(max_score)
print(articles_link[index])
print(articles_list[index])
