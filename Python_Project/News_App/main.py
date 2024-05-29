import requests
from time import time


class News_App:
    def __init__(self):
        self.url_total_choices = [
            "Apple|https://newsapi.org/v2/everything?q=Apple&sortBy=popularity&apiKey=bfebfe3785554981a76ff7264ebf1512",
            "Sport|https://newsapi.org/v2/everything?q=sport&sortBy=popularity&apiKey=bfebfe3785554981a76ff7264ebf1512",
            "Tech|https://newsapi.org/v2/everything?q=tech&sortBy=popularity&apiKey=bfebfe3785554981a76ff7264ebf1512",
            "Microsoft And Windows|https://newsapi.org/v2/everything?q=microsoft&q=windows&sortBy=popularity&apiKey=bfebfe3785554981a76ff7264ebf1512"
        ]
        self.url_choice = self.topics().split('|')[1]  # Extract only the URL part
        time_bf_rq = time()
        self.news = self.get_request()
        time_af_rq = time()
        print(f"The Total Time It Took To Get The Request Was {int(time_af_rq) - int(time_bf_rq)} seconds.\n\n\n")
        self.page = 1
        print(f"Page {self.page}:")
        while True:
            self.page += 1
            self.filtered_news = self.filter_news()
            choice = self.format_news(self.filtered_news)
            if not len(choice) == 0:
                break


    def topics(self):
        print("\n\nWelcome To My News App!\nPlease Choose Your News Interest!")
        for i, url in enumerate(self.url_total_choices, start=1):
            print(f"   {i}. {url.split('|')[0]}")
        while True:
            topic_choice = input(">>> ")
            try:
                int_topic_choice = int(topic_choice)
            except ValueError:
                print("Please Enter The Number Of The Topic!\n")
                continue

            if 1 <= int_topic_choice <= 4:
                print(f"\n\nGood Taste! Generating Your Feed Related To {(self.url_total_choices[int_topic_choice - 1]).split('|')[0]},")
                return self.url_total_choices[int_topic_choice - 1]
            else:
                print("The Index Entered Is Out Of Range! Please Enter between 1 and 4\n")

    def get_request(self):
        response = requests.get(self.url_choice)
        dict_response = response.json()
        return dict_response["articles"]

    def filter_news(self):
        filtered_news = []
        for valid_news in self.news:
            if valid_news["title"] != "[Removed]":
                filtered_news.append(valid_news)
            if len(filtered_news) == self.page*5:
                break
        return filtered_news[(self.page - 1)*5:self.page*5]
    
    def format_news(self, filtered_news):
        for i, list_string in enumerate(filtered_news, start=1):
            print(f'{i}. {list_string["title"]}.\n'
                  f'{list_string["description"]}\n\n'
                  f'Source: {list_string["url"]}\n'
                  f'Published At: {list_string["publishedAt"][:10]}\n\n')
        return input("\n\nType 'Exit' Or Press Enter To Continue... ")


if __name__ == "__main__":
    News_App()
