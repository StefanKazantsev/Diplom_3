import string
import allure
import requests
import random
from urls import Urls

@allure.step('Создание нового пользователя')
def register_new_user():
    login_pass_name = login_pass_name_courier_dto()
    response = requests.post(f'{Urls.url_register_new_user}', data=login_pass_name)
    assert response.status_code == 200 #and response.json() == {"success": 'true'}
    return login_pass_name


@allure.step('Создание логина/пароля/имени пользователя')
def login_pass_name_courier_dto():
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    email = f'test{generate_random_string(10)}@test.ru'
    password = generate_random_string(10)
    name_user = generate_random_string(10)

    payload = {
        "name": name_user,
        "email": email,
        "password": password
    }

    return payload