import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://www.flipkart.com/search?q=iphone&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off"
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

products = soup.find_all('div', class_='tUxRFH')  

names, prices, ratings, features, reviews, links, images = [], [], [], [], [], [], []

for product in products[:12]: 
    
    name_tag = product.find('div', class_='KzDlHZ')
    names.append(name_tag.get_text() if name_tag else None)

    price_tag = product.find('div', class_='Nx9bqj _4b5DiR')
    prices.append(price_tag.get_text() if price_tag else None)

    rating_tag = product.find('div', class_='XQDdHH')
    ratings.append(rating_tag.get_text() if rating_tag else None)

    feature_tag = product.find('div', class_='J+igdf')
    features.append(feature_tag.get_text() if feature_tag else None)

    review_tag = product.find('span', class_='Wphh3N')
    reviews.append(review_tag.get_text() if review_tag else None)

    link_tag = product.find('a', class_='CGtC98')
    links.append("https://www.flipkart.com" + link_tag['href'] if link_tag else None)

    image_tag = product.find('img', class_='DByuf4')
    images.append(image_tag['src'] if image_tag else None)

data = {
    'Name': names,
    'Price': prices,
    'Rating': ratings,
    'Features': features,
    'Reviews': reviews,
    'Link': links,
    'Image': images
}

df = pd.DataFrame(data)
print(df)

df.to_csv("mobile.csv", index=False)
