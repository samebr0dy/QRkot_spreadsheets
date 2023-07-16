# Проект QRKot
## Краткое описание
API-приложение для Благотворительного фонда поддержки котиков QRKot.
Фонд собирает пожертвования на различные целевые проекты: на медицинское обслуживание нуждающихся хвостатых, на обустройство кошачьей колонии в подвале, на корм оставшимся без попечения кошкам — на любые цели, связанные с поддержкой кошачьей популяции.
## Возможности
В данном приложении реализовано:
- Создание пожертвований для существующих проектов
- Все пожертвования идут в общий фонд, откуда средства распределяются по открытым проектам
- Когда проект набирает нужную сумму поддержки, деньги из фонда распределяются следующему открытому проекту
- Если открытых проектов нет, средства в фонде распределяться при создании следующего проекта
- Возможность создания Google таблицы, где будут показаны и отсортированы по скорости зыкрытия проекты.

**Более подробное описание API-запросов можно увидеть по эндпоинту `/docs` в запущенном проекте.**

## Технологии
В данном проекте задействованны следующие зависисмости:
* Python 3.7
* FastAPI
* SQLAlchemy
* Alembic
* Uvicorn
* Google API
* AioGoogle

## Установка проекта

1. Склонируйте репозиторий на своё устройство:
   
   - `git clone https://github.com/samebr0dy/cat_charity_fund.git`
  
2. Перейдите в папку проекта, установите вирутальное окружение и войдите в него:

   - `cd cat_charity_fund`

   - *Windows:*
     `python -m venv venv && . venv/Scripts/activate`

     *Linux:*
     `python3 -m venv venv && . venv/bin/activate`

3. Обновите `pip` и установите зависимости:

   - *Windows:*
     `python -m pip install --upgrade pip`

     *Linux:*
     `python3 -m pip install --upgrade pip`
   
   - `pip install -r requirements.txt`

4. Создайте файл `.env` в корневом каталоге на одном уровне с `/app`, `/alembic`, `/tests`, заполните его, следуя образцу из файла `.env.example` в той же корневой директории:

   - `touch .env`

   - Содержимое файла `.env.example`
     ```
     APP_TITLE=QRKot  # Название приложения
     DESCRIPTION=Сервис пожертвований  # Описание приложения
     SECRET=[A-Za-z0-9_-]  # В эту перемнную вводится случайный набор символов
     DATABASE_URL=sqlite+aiosqlite:///./qrkot.db  # Здесь вводится подключение к базе данных
     FIRST_SUPERUSER_EMAIL=example@mail.com  # E-mail для создания суперпользователя
     FIRST_SUPERUSER_PASSWORD=password  # Пароль для создания суперпользователя

     # Следующие данные берутся с json-файла Google API, заполните их своими данными
     TYPE=service_account
     PROJECT_ID=mom-wonderful-w0m4n
     PRIVATE_KEY_ID=9b3a...
     PRIVATE_KEY="-----BEGIN PRIVATE KEY-----\nSOME_STRANGE_SYMBOLS\n-----END PRIVATE KEY-----\n"  # Указывайте private_key в кавычках, чтобы не было в будущем проблем с авторизацией
     CLIENT_EMAIL=somename-498@mom-wonderful-w0m4n.iam.gserviceaccount.com
     CLIENT_ID=1111222233334444
     AUTH_URI=https://accounts.google.com/o/oauth2/auth
     TOKEN_URI=https://oauth2.googleapis.com/token
     AUTH_PROVIDER_X509_CERT_URL=https://www.googleapis.com/oauth2/v1/certs
     CLIENT_X509_CERT_URL=https://www.googleapis.com/robot/v1/metadata/x509/somename-498%40mom-wonderful-w0m4n.iam.gserviceaccount.com
     UNIVERSE_DOMAIN=googleapis.com

     EMAIL=your_adress@gmail.com  # Ваш e-mail адрес Google-аккаунта
     ```
## Запуск проекта
1. Выполнить миграции Alembic
   
   - `alembic upgrade head`
  
2. Запустить приложение через Uvicorn:
   
   - `uvicorn app.main:app --reload`

## Примеры запросов API

Чтобы получить **все эндпоинты проекта и примеры запросов и ответов приложения**, вы можете перейти на **документацию приложения**, расположенного на следующих URL:

  - `http://localhost/api/docs/`
  - `http://localhost/api/redoc/`

Но если всё-таки лень искать, то вот пару примеров :+1::

  * Запрос для получения всех проектов приложения
    ```
    GET /charity_project
    ```

  * Ответ
    ```
    [
        {
          "id": 1,
          "name": "WatchCats",
          "description": "Сбор приюта WatchCats на питание пушистых комочков",
          "full_amount": 150000,
          "invested_amount": 150000,
          "create_date": "2023-07-10T12:25:35.144Z",
          "close_date": "2023-07-12T19:10:55.144Z",
          "fully_invested": true
        },
        {
          "id": 2,
          "name": "Лечение больных котят",
          "description": "Фонд Cat&Care собирает деньги на лечение котов и кошек от беготни по всей квартире",
          "full_amount": 10000,
          "invested_amount": 728,
          "create_date": "2023-04-11T10:01:10.337Z",
          "close_date": null,
          "fully_invested": false
        }
    ]
    ```

* Запрос создания пожертвования
  ```
  POST /donation
  {
    "full_amount": 2000,
    "comment": "чисто на похавать малым"
  }
  ```

* Ответ
  ```
  {
      "id": 14,
      "full_amount": 2000,
      "comment": "чисто на похавать малым",
      "create_date": "2023-04-12T20:20:20.202Z"
  }
  ```

## Разработчики
Над проектом трудились:

  Яндекс.Практикум @Yandex-Practicum

Не трудились:

  Илья Шустров @samebr0dy
