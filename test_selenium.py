from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.common.keys import Keys
import pytest
"""
    go to https://www.saucedemo.com/
    find the username box 
    enter username
    find the passwort box 
    enter passwort 
    find login butten
    click login button
"""

def test_saucedemo_login():
    driver = webdriver.Chrome()

    driver.get("https://www.saucedemo.com/")


    username = driver.find_element(By.ID, "user-name")

    password = driver.find_element(By.ID, "password" )
    username.send_keys("standard_user")
    time.sleep(2)
    password.send_keys("secret_sauce"+ Keys.ENTER)
    time.sleep(2)
    product_name = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert "Sauce Labs Backpack" in product_name
    driver.quit()

"""
Aufgabe 2
alle user arten prüfen
"""

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

@pytest.mark.parametrize("username", [
    "standard_user",
    "problem_user",
    "performance_glitch_user",
    "locked_out_user"
])

def test_login_all_user(driver, username):
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys("secret_sauce" + Keys.ENTER)
    time.sleep(2)

    if username == "locked_out_user":
        error = driver.find_element(By.CLASS_NAME, "error-message-container").text
        assert "locked out" in error.lower()
    else:
        assert "inventory" in driver.current_url


