import os
import requests
from bs4 import BeautifulSoup


hacker_news = requests.get('https://news.ycombinator.com').text

soup = BeautifulSoup(hacker_news, 'html.parser')

headline = soup.find_all('tr', class_="athing submission")

saved_data_folder = "folder"

saved_data_txt = "data_from_hacker news.txt"

if not os.path.exists(saved_data_folder):
    os.makedirs(saved_data_folder)
combo = os.path.join(saved_data_folder, saved_data_txt )

head_1 = 0
with open(combo, 'w') as headline_up:
    headline_up.write("These are the Hacker news headlines:\n\n")

for head in headline:
    head_1 += 1
    with open(combo, 'a') as data_txt:
        data_txt.write(f"{head.text}\n")

print("done")





