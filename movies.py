import requests
from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

res = requests.get(URL)

soup = BeautifulSoup(res.text, "html.parser")

movie_span = soup.find_all("h3", class_="title")

movies = [m.text for m in movie_span]
movies = movies[::-1]
for m in movies:
    with open("movies.txt", "a", encoding="utf-8") as f:
        f.write(f"{m}\n")

print("Completed")
