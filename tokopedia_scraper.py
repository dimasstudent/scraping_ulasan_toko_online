from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time
import os
import csv 

current_dir = os.path.dirname(os.path.abspath(__file__))

driver_path = os.path.join(current_dir, 'chromedriver-linux64', 'chromedriver')

service = Service(executable_path=driver_path)

url = 'https://www.tokopedia.com/msi-official-store/review'

print("looking for chromedriver ...")
driver = webdriver.Chrome(service=service)
print("driver found!")

driver.get(url)

time.sleep(5)

data_reviews = []

for i in range(0, 20): 
      soup = BeautifulSoup(driver.page_source, 'html.parser')
      containers = soup.find_all('article', attrs={'class': 'css-1pr2lii'})
      for container in containers:
          try:   
             review = container.find('span', attrs={'data-testid': 'lblItemUlasan'})
             data_reviews.append(review.get_text(strip=True))
          except Exception as e:
              print(f"Error : {e}")
      time.sleep(2)
      driver.find_element(By.CSS_SELECTOR, "button[aria-label='Laman berikutnya']").click()
      time.sleep(3)

with open('out/tokopedia_reviews.csv', mode='w', newline='', encoding='utf-8') as file:
      writer = csv.writer(file)
      for review in data_reviews:
            writer.writerow([review])
