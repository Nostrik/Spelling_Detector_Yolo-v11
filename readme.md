# Defect Detection

Простое приложение для поиска дефектов на фотографиях строительных конструкций.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Ultralytics YOLO](https://img.shields.io/badge/YOLO-Ultralytics-111F68?logo=ultralytics&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-8CAAE6?logo=python&logoColor=white)

## 📑 Что умеет
- Вход по логин пароль.
- Загружать фотографии.
- Находить дефекты с помощью нейросети.
- Показывать найденные дефекты на фото.
- Выделять дефекты цветной маской.
- Скачивать обработанное изображение.

## ✅ Регистрация пользователя
Хэш пароля создать через generate_password.py, записать информацию в .streamlit/secrets.toml<br>
Структура такая:<br>
[auth]<br>
username = "username"<br>
password = "password"<br>
salt = "salt"

## 🔍 Как работает
Пользователь загружает фотографию и нажимает кнопку анализа. Приложение проверяет изображение с помощью модели YOLO и показывает результат.

## Демо
<p align="center">
  <img src="docs/spelling_detector_demo.jpg" alt="Скриншот приложения" width="700">
</p>

## 📂 Структура проекта
```
├── app.py/
│   ├── app.py                 # Основной интерфейс Streamlit 
│   └── auth.py                # Авторизация пользователя
│
├── backend/
│   ├── __init__.py
│   ├── soft_fly_yolo.ipynb    # Colab ноутбук с обучением модели
│   ├── model.py               # Загрузка модели и обнаружение дефектов
│   ├── processing.py          # Обработка изображений
│   └── logging_config.py      # Настройки логирования
│
├── weights/
│   └── best.pt                # Веса обученной модели
│
├── .streamlit/
│   ├── config.toml            # Настройки Streamlit
│   └── secrets.toml           # Секретные данные
│
├── .gitignore
├── pyproject.toml             # Зависимости и настройки Poetry
├── poetry.lock
├── show_tree.py
└── README.md
```
## ⚙️ Используемые технологии
- Python
- Streamlit
- YOLO
- PyTorch
- OpenCV
- Pillow

## 🚀 Запуск
1. Установить зависимости.
2. Запустить приложение командой:

```bash
poetry run python -m streamlit run app/app.py