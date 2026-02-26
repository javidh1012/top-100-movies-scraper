import requests

from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

# Write your code below this line 👇
response = requests.get(url=URL)
web_text = response.text

soup =BeautifulSoup(web_text,"html.parser")

movie_names = soup.find_all(name="h3",class_="title")
movies = [movie_name.getText()  for movie_name in movie_names]
movies.reverse()
print(movies)


with open(f"movie.txt",mode="w",encoding="utf-8") as file:
    for movie in movies:
         file.write(f"{movie}\n")
