# fetch data from the website and export to excel
from exporter import export_data
import requests
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
from urllib.parse import urlparse

def fetch_data(url, name_tag, name_class, price_tag, price_class):
    try:  
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            
            names = soup.find_all(name_tag, class_=name_class)
            name_data = [element.text.strip() for element in names]
            
            prices = soup.find_all(price_tag, class_=price_class)
            price_data = [price.text.strip() for price in prices]
            
            links = soup.find_all("a", class_="core")
            base_url = f"{urlparse(url).scheme}://{urlparse(url).netloc}"
            full_links = [base_url + link.get('href') for link in links]
                 
            if not name_data:
                print('No data found for tag: {} and class: {}'.format(name_tag, name_class) + "... trying Playwright")
                with sync_playwright() as p:
                    browser = p.chromium.launch(headless=True)
                    page = browser.new_page()
                    page.goto(url)
                    page.wait_for_selector('a.core')
                    links = page.query_selector_all('a.core')
                    name_data = [element.inner_text().strip() for element in links]
                    browser.close()
                    
                    
            if not full_links:
                print('No links found .... trying Playwright')
                with sync_playwright() as p:
                    browser = p.chromium.launch(headless=True)
                    page = browser.new_page()
                    page.goto(url)
                    page.wait_for_selector(f'{price_tag}.{price_class}')
                    links = page.query_selector_all(f'{price_tag}.{price_class}')
                    full_links = [base_url + link.get_attribute('href') for link in links]
                    browser.close()
                    
                    
            if not full_links:
                print('No links found for class: core' + " even with Playwright")
            if not name_data:
                print('No data found for tag: {} and class: {}'.format(name_tag, name_class) + " even with Playwright")
            print('Data fetched successfully.')
            return {
        "Product Name": name_data,
        "Price": price_data,
        "Product Link": full_links
                    }
            
            
        else:            
            print('Failed to fetch data. Status code: {}'.format(response.status_code))
    except Exception as e:
        print('Error fetching data: {}'.format(e))


result = fetch_data("https://www.jumia.co.ke/catalog/?q=boots", 'h3', 'name', 'div', 'prc')

export_data(result, 'output_data_excel.xlsx', 'excel')

