import logging
import time
import sys
import io
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, WebDriverException


sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
logging.basicConfig(
    filename="store_check.log",
    level=logging.INFO,
    format="%(asctime)s - [%(levelname)s] - %(message)s",
    encoding="utf-8"
)

def check_item_availability(url):
    logging.info(f"URL: {url}")


    edge_options = Options()
    edge_options.add_argument("--disable-blink-features=AutomationControlled")
    driver = None
    try:
    

        driver = webdriver.Edge(options=edge_options)
        driver.get(url)
        time.sleep(20) 
        logging.info(f"Заголовок страницы: {driver.title}")

    
        try:
          
            buy_button = driver.find_elements(By.CSS_SELECTOR, ".product-page__aside-container")
            if not buy_button:
                logging.warning("Элементы корзины не найдены")
                return "Не удалось определить"

            page_content = driver.page_source.lower()
            
            if "В корзину" in page_content or "Купить сейчас" in page_content:
                status = "В НАЛИЧИИ"
                logging.info(f"Результат анализа: Товар доступен для покупки.")
            elif "сообщить о поступлении" in page_content or "нет в наличии" in page_content:
                status = "ОТСУТСТВУЕТ"
                logging.warning(f"Результат анализа: Товар закончился")
            else:
                status = "НЕОПРЕДЕЛЕН"
                logging.error("Не удалось найти наличия на странице")

            return status

        except NoSuchElementException as e:
            logging.error(f"Ошибка при поиске элементов на странице {e}")
            return "Ошибка "

    except WebDriverException as e:
        logging.critical(f"ошибка  {e}")
        print(f"ошибка: {e}")
    except Exception as e:
        logging.exception(f"ошибка {e}")
    finally:
        if driver:
            driver.quit()
            logging.info("Сессия браузера закрыта")



if __name__ == "__main__":
    target_url = "https://www.wildberries.ru/catalog/138210498/detail.aspx?targetUrl=MI"
    result = check_item_availability(target_url)
    
    print(f"\nСтатус товара: {result}")
    logging.info(f"Итоговый статус: {result}")