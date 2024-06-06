from bs4 import BeautifulSoup
import requests
import pandas as pd
import schedule
import time
from datetime import datetime
import tkinter


def check_news():
    # Parsing the webpage
    response = requests.get("https://sslecal2.investing.com/")
    news_link_text = response.text
    soup = BeautifulSoup(news_link_text, "html.parser")
    article_tag_list = soup.find_all(name="tr", id=True, onclick=True)

    # Volatility check, 1:Low, 2:Medium, 3:High important news
    volatility_dict = {
        "1": "Low Volatility Expected",
        "2": "Moderate Volatility Expected",
        "3": "High Volatility Expected",
    }
    volatility = volatility_dict[spinbox_volatility.get()]  # taken fro GUI

    # Currency check , USD/EUR
    extracted_news_list = []
    if usd_checked_state.get() == 1:
        usa_tag_list = [item for item in article_tag_list if "USD" in item.get_text()
                        and "Speaks" not in item.get_text()
                        and "Crude Oil Inventories" not in item.get_text()
                        and "Meetings" not in item.get_text()]

        for article_tag in usa_tag_list:
            tag = article_tag.find(name="td", class_="sentiment", title=volatility)
            if not tag is None:
                extracted_news_list.append(article_tag)
    if eur_checked_state.get() == 1:
        eur_tag_list = [item for item in article_tag_list if "EUR" in item.get_text()
                        and "Speaks" not in item.get_text()
                        and "Crude Oil Inventories" not in item.get_text()
                        and "Meetings" not in item.get_text()]

        for article_tag in eur_tag_list:
            tag = article_tag.find(name="td", class_="sentiment", title=volatility)
            if not tag is None:
                extracted_news_list.append(article_tag)

    print("----------------------")
    print(extracted_news_list)
    print(len(extracted_news_list))

    cleaned_list = [["date", "time", "currency", "news", "Previous", "Forecast", "Actual"]]
    for high_tags in extracted_news_list:
        release_time = high_tags.get("event_timestamp")
        combined_datetime = datetime.strptime(release_time, "%Y-%m-%d %H:%M:%S")
        date_part = combined_datetime.date()
        time_part = combined_datetime.time()
        print(time_part)
        news_country_field = high_tags.find(name="td", class_="flagCur").get_text()
        news_country = news_country_field[2:]  # to delete 2 first blank spaces in the field
        print(news_country)
        news_title = high_tags.find(name="td", class_="left event").get_text()
        print(news_title)
        news_prev = high_tags.find(name="td", class_="prev").get_text()
        print(news_prev)
        news_fore = high_tags.find(name="td", class_="fore").get_text()
        print(news_fore)
        news_act = high_tags.find(name="td", class_="bold").get_text()
        print(news_act)
        print("-----------")
        cleaned_list.append([date_part, time_part, news_country, news_title, news_prev, news_fore, news_act])

    print(cleaned_list)
    print(volatility)

    # Export to excell file in the root of program by Pandas
    df = pd.DataFrame(cleaned_list)
    output_file = 'my_panda_list.xlsx'
    df.to_excel(output_file, sheet_name='Sheet1', index=False, engine='openpyxl')



# GUI interface bu Tkinter module
window = tkinter.Tk()
window.title("News Scraping")
window.minsize(width=240, height=140)


label_volatility = tkinter.Label(text="Volatility")
label_volatility.grid(row=0, column=0, pady=10, padx=20)

spinbox_volatility = tkinter.Spinbox(from_=1, to=3, width=5)
spinbox_volatility.grid(row=0, column=1)

usd_checked_state = tkinter.IntVar()
checkbutton_usd = tkinter.Checkbutton(text="USD", variable=usd_checked_state)
usd_checked_state.get()
checkbutton_usd.grid(row=1, column=0)

eur_checked_state = tkinter.IntVar()
checkbutton_eur = tkinter.Checkbutton(text="EUR", variable=eur_checked_state)
eur_checked_state.get()
checkbutton_eur.grid(row=2, column=0)

button_scrape = tkinter.Button(text="Lets Scrape",width=15 , command=check_news)
button_scrape.grid(row=2, column=1)



window.mainloop()

# check_news()

# schedule.every().day.at("00:28").do(check_news)
#
# while True:
#     schedule.run_pending()
#     time.sleep(1)
