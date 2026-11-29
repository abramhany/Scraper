from decimal import Decimal
import requests
import os
from bs4 import BeautifulSoup
import  time
from urllib.parse import urljoin
from schema.book_data import Book_data
from time import gmtime, strftime
from pprint import pprint
import json



def page_parser(url: str,page_number:str="1", timeout: float = 10,name=None):
    if not name:
        location = f"cache\\catalogue-page-{page_number}.html"
    else:
         location = f"cache\\{name}.html"
    if not os.path.exists(location):
        time.sleep(3)
        res = requests.get(

            url,
            headers={
                "user-agent": "FlyRankInternshipA9/1.0 (https://github.com/abramhany/Scraper)"
            },
            timeout=timeout,

        )

        print('FETCH')

        if res.status_code == 200:

            with open(location, "w", encoding="utf-8") as file:
                file.write(res.text)
                file.close()
            size = os.path.getsize(location)/1024
            print(f"the size is {size} KB")
        else:

            print("Bad connection")

    else:

        print('CACHE HIT')

    
    
    return location

def url_joiner(original_url,links):

    abs_urls = []

    for link in links:
        if link.startswith("catalogue/"):
                        absolute_url = urljoin(original_url, link)
        else :
                        link = "catalogue/" + link 
                        absolute_url = urljoin(original_url, link)
        abs_urls.append(absolute_url)

    return abs_urls

def link_parser(loctaion):
    try:
        with open(loctaion)as file:
        
            soup = BeautifulSoup(file,'html.parser')

    except FileNotFoundError as e:
        return e
    
    rows = soup.find_all('div',class_='image_container')
    next_url = soup.find('li',class_='next').find('a').get('href')
    urls = [row.find('a').get('href') for row in rows]
    
    urls.append(next_url)

    return urls


def book_parser(linked_dic:dict,timeout=5):
    books_data = []

    for original_link , book_links in linked_dic.items():
         
         for link in book_links:

            time.sleep(2)
            try:
                res = requests.get(
                    link,
                    headers={
                        "user-agent": "FlyRankInternshipA9/1.0 (https://github.com/abramhany/Scraper)"
                    },
                    timeout=timeout
                )
            except Exception as e:
                return e
            soup = BeautifulSoup(res.text,'html.parser')
            book_name = soup.find('div',class_="col-sm-6 product_main").find('h1').get_text()
            money = soup.find('p',class_="price_color").get_text()[2:]
            price = float(money.strip())
            stock = soup.find('p',class_="instock availability").get_text(strip=True)
            description = soup.find("article",class_="product_page").find_all('p')[3].get_text()
            time_new = strftime("%Y-%m-%dT%H:%M:%SZ", gmtime())

            if soup.find("p",class_="star-rating One"):
                review_star = "One"
            elif soup.find("p",class_="star-rating Two"):
                review_star = "Two"
            elif soup.find("p",class_="star-rating Three"):
                review_star = "Three"
            elif soup.find("p",class_="star-rating Four"):
                review_star = "Four"
            else:
                review_star = "Five"
            try: 

                book_json =Book_data(title= book_name,
                        product_url=link,
                        price_gbp=price,
                        description=description,
                        source_page=original_link,
                        availability_text=stock,
                        fetched_at=str(time_new),
                        rating_text=review_star
                        ).model_dump_json(indent=8)
                

                if not os.path.exists("output\\books.json"):
                            
                            with open("output\\books.json",'w')as file:

                                file.write(book_json)
                                file.close()

                else :
                         with open("output\\books.json",'+a')as file:
                            file.write(book_json)
                            file.close()

                books_data.append(book_json)

            except Exception as e :

                error = {e:book_json}
                json_error = json.dumps(error,indent=2)

                if not os.path.exists("output\\Error.json"):
                    with open("output\\Error.json",'w')as file:
                        file.write(json_error)
                        file.close()
                else :
                    with open("output\\Error.json",'+a')as file:
                        file.write(json_error)
                        file.close()
            print(book_json)

    return books_data
if __name__ == "__main__":

    book_url = "https://books.toscrape.com/robots.txt"
    abs_url = "https://books.toscrape.com/"
    site_url = ["https://books.toscrape.com/catalogue/page-1.html"]

    res = requests.get(book_url, timeout=5)
    
    if res.status_code == 404:
    
        print("No robots file found")

    all_urls = []
    link_dict = {}
    for i in range(1,4,1):
        
        location = page_parser(site_url[i-1], str(i),timeout=5,)

        urls = link_parser(location)
        abs_urls = url_joiner(abs_url,urls)
        link_dict[site_url[i-1]] = abs_urls
        site_url.append(abs_urls.pop(-1)) 
        all_urls.extend(abs_urls)
print(link_dict)
print(len(link_dict))

cache_lenght = len(os.listdir("cache\\"))

print(f"pages= {cache_lenght}")
print(f"discovered urls= {len(all_urls)}")
print(f"unique urls= {len(set(all_urls))}")

print(site_url)
book = book_parser(link_dict)

pprint(book[0])
print(f"detail_pages= {len(set(book))}")