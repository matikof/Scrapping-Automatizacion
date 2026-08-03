from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as Ec

driver =webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")

usuario = driver.find_element(By.ID, "username")
password = driver.find_element(By.ID, "password")
boton = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

usuario.send_keys("tomsmith")
password.send_keys("SuperSecretPassword!")
boton.click()
espera = WebDriverWait(driver, 10)

mensaje = espera.until(Ec.visibility_of_element_located((By.ID, "flash"))).text

print(mensaje)

driver.quit()