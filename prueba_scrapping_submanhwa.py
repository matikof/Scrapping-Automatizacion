from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as Ec

driver = webdriver.Chrome()
driver.get("https://submanhwa.com/serie/yerno-de-una-familia")

espera = WebDriverWait(driver, 10)


links_capitulos = driver.find_elements(By.CLASS_NAME, "chapter-link").__getitem__("href")
print(links_capitulos)

driver.quit()
