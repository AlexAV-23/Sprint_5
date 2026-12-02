import pytest
import requests
from pathlib import Path
from selenium import webdriver
from constants import TEST_PASSWORD, BASE_URL
from helpers import mail_generation


@pytest.fixture
def driver():
    # setup до yield 
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    yield driver

    # teardown после yield
    driver.quit()


@pytest.fixture
def registered_user():
    email = mail_generation()
    password = TEST_PASSWORD

    response = requests.post(
        f"{BASE_URL}/api/signup",
        json={
            "email": email,
            "password": password,
            "submitPassword": password,
        })

    if response.status_code != 201:
        raise RuntimeError(
            f"Precondition failed: пользователь не создан, \
            код {response.status_code}, ответ: {response.text}"
        )

    return email



