from bs4 import BeautifulSoup
import requests
import csv
import schedule
import time
from datetime import datetime


def check_news():
    response = requests.get("https://sslecal2.investing.com/")
    news_link_text = response.text

    soup = BeautifulSoup(news_link_text, "html.parser")

    article_tag_list = soup.find_all(name="tr", id=True, onclick=True)

    usa_tag_list = [item for item in article_tag_list if "EUR" in item.get_text()
                    and "Speaks" not in item.get_text()
                    and "Crude Oil Inventories" not in item.get_text()
                    and "Meetings" not in item.get_text()]

    high_effect_news = []
    for article_tag in usa_tag_list:
        tag = article_tag.find(name="td", class_="sentiment", title="Moderate Volatility Expected")
        if not tag is None:
            high_effect_news.append(article_tag)

    print("----------------------")
    print(high_effect_news)
    print(len(high_effect_news))

    cleaned_list = [["date", "time", "news", "Previous", "Forecast", "Actual"]]
    for high_tags in high_effect_news:
        time = high_tags.get("event_timestamp")
        combined_datetime = datetime.strptime(time, "%Y-%m-%d %H:%M:%S")
        date_part = combined_datetime.date()
        time_part = combined_datetime.time()
        print(time_part)
        news_title = high_tags.find(name="td", class_="left event").get_text()
        print(news_title)
        news_prev = high_tags.find(name="td", class_="prev").get_text()
        print(news_prev)
        news_fore = high_tags.find(name="td", class_="fore").get_text()
        print(news_fore)
        news_act = high_tags.find(name="td", class_="bold").get_text()
        print(news_act)
        print("-----------")
        cleaned_list.append([date_part, time_part, news_title, news_prev, news_fore, news_act])

    print(cleaned_list)

    output_file = "my_list.csv"
    with open(output_file, mode="w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerows(cleaned_list)


check_news()

# schedule.every().day.at("00:28").do(check_news)
#
# while True:
#     schedule.run_pending()
#     time.sleep(1)
