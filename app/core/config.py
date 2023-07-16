from typing import Optional

from pydantic import BaseSettings, EmailStr


class Settings(BaseSettings):
    app_title: str = 'QRKot'
    description: str = 'Описание здеся'
    database_url: str = 'sqlite+aiosqlite:///./qrkot.db'
    secret: str = 'SECRET'
    first_superuser_email: Optional[EmailStr] = None
    first_superuser_password: Optional[str] = None
    type: Optional[str] = None
    project_id: Optional[str] = None
    private_key_id: Optional[str] = None
    private_key: Optional[str] = None
    client_email: Optional[str] = None
    client_id: Optional[str] = None
    auth_uri: Optional[str] = None
    token_uri: Optional[str] = None
    auth_provider_x509_cert_url: Optional[str] = None
    client_x509_cert_url: Optional[str] = None
    email: Optional[str] = None

    # Название и Версия Google API
    google_sheets_version = 'v4'
    google_drive_version = 'v3'

    # Константы для Google Sheets API
    g_sheets_consts = {
        'title': 'Лист1',  # Название листа таблицы
        'gridProperties': {  # Параметры размера таблицы
            'rowCount': 500,
            'columnCount': 3
        },

        # Параметр направления ввода данных в таблицу
        'majorDimension': 'ROWS',

        # Параметр range определяет диапазон вводимых данных
        # A1 - колонка и клетка, с которых начинается ввод собранных данных
        # C - колонка, на которой заканчивается диапазон вводимых данных
        'range': 'A1:C'
    }

    class Config:
        env_file = '.env'


settings = Settings()
