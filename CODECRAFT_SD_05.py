import requests
from bs4 import BeautifulSoup
import csv

def scrape_books_to_csv():
    url = "http://books.toscrape.com/catalogue/page-1.html"

    response = requests.get(url)
    if response.status_code != 200:
        print("Falha ao acessar o site")
        return

    soup = BeautifulSoup(response.text, 'html.parser')

    products = soup.find_all('article', class_='product_pod')

    with open('products.csv', mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Nome', 'Preço (£)', 'Avaliação'])

        for product in products:
            name = product.h3.a['title']
            price = product.find('p', class_='price_color').text.strip().replace('£', '')
            rating_class = product.p['class'][1]  # e.g., 'Three', 'Five'
            rating = convert_rating(rating_class)
            writer.writerow([name, price, rating])

    print("Scraping concluído. Dados salvos em 'products.csv'.")

def convert_rating(rating_str):
    rating_map = {
        'One': 1,
        'Two': 2,
        'Three': 3,
        'Four': 4,
        'Five': 5
    }
    return rating_map.get(rating_str, 0)

if __name__ == "__main__":
    scrape_books_to_csv()
