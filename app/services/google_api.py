from datetime import datetime

from aiogoogle import Aiogoogle

from app.core.config import settings

FORMAT = '%Y/%m/%d %H:%M:%S'


async def spreadsheets_create(wrapper_services: Aiogoogle) -> str:
    now_date_time = datetime.now().strftime(FORMAT)
    service = await wrapper_services.discover(
        'sheets',
        settings.google_sheets_version
    )
    spreadsheet_body = {
        'properties': {'title': f'Отчет от {now_date_time}',
                       'locale': 'ru_RU'},
        'sheets': [{'properties': {
            'sheetType': 'GRID',
            'sheetId': 0,
            'title': settings.g_sheets_consts['title'],
            'gridProperties': settings.g_sheets_consts['gridProperties']}}]
    }
    response = await wrapper_services.as_service_account(
        service.spreadsheets.create(json=spreadsheet_body)
    )
    spreadsheet_id = response['spreadsheetId']
    return spreadsheet_id


async def set_user_permissions(
        spreadsheet_id: str,
        wrapper_services: Aiogoogle
) -> None:
    permissions_body = {'type': 'user',
                        'role': 'writer',
                        'emailAddress': settings.email}
    service = await wrapper_services.discover(
        'drive',
        settings.google_drive_version
    )
    await wrapper_services.as_service_account(
        service.permissions.create(
            fileId=spreadsheet_id,
            json=permissions_body,
            fields='id'
        ))


async def spreadsheets_update_value(
        spreadsheet_id: str,
        projects: list,
        wrapper_services: Aiogoogle
) -> None:
    count_projects = len(projects)
    now_date_time = datetime.now().strftime(FORMAT)
    service = await wrapper_services.discover(
        'sheets',
        settings.google_sheets_version
    )
    table_values = [
        ['Отчет от', now_date_time],
        ['Топ проектов по скорости закрытия'],
        ['Название проекта', 'Время сбора', 'Описание']
    ]

    for proj in projects:
        time_of_collection = proj['close_date'] - proj['create_date']
        new_row = (
            [proj['name'], str(time_of_collection), proj['description']]
        )
        table_values.append(new_row)

    update_body = {
        'majorDimension': settings.g_sheets_consts['majorDimension'],
        'values': table_values
    }
    response = await wrapper_services.as_service_account(  # noqa
        service.spreadsheets.values.update(
            spreadsheetId=spreadsheet_id,
            range=f'{settings.g_sheets_consts["range"]}{3+count_projects}',
            valueInputOption='USER_ENTERED',
            json=update_body
        )
    )
