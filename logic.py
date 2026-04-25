import requests  # Подключаем библиотеку requests, чтобы отправлять HTTP-запросы к API
import time  # Подключаем библиотеку time, чтобы использовать функцию sleep для задержки





def generate_image(prompt):
    time.sleep(2)
    # Создаём функцию generate_image.
    # Она принимает один параметр: prompt.
    # prompt - это текстовое описание картинки, которую нужно сгенерировать.

    url = f"https://image.pollinations.ai/image/{prompt}"
    # Создаём адрес запроса.
    # Внутрь URL подставляется значение переменной prompt.
    # Именно по этому адресу мы обращаемся к сервису генерации изображений.

    response = requests.get(url)
    # Отправляем GET-запрос на сервер.
    # В ответ сервер должен вернуть данные изображения.

    if response.status_code == 200:
        file_path = "image.jpg"
        with open(file_path, "wb") as f:
            f.write(response.content)
        return ("ok", file_path)

    elif response.status_code == 429:
        return ("limit", None)

    elif response.status_code == 400:
        return ("bad_prompt", None)

    else:
        return ("error", None)