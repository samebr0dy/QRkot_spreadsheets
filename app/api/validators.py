from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import charityproject_crud
from app.models import CharityProject


async def check_charityproject_exists(
        charity_project_id: int,
        session: AsyncSession
) -> CharityProject:
    """Проверка проекта по id."""
    charity_project = await charityproject_crud.get(
        obj_id=charity_project_id, session=session
    )
    if charity_project is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Проект не найден'
        )
    return charity_project


async def check_charityproject_unique_name(
        charity_project_name: str,
        session: AsyncSession
) -> None:
    """Проверка на уникальность имени проекта."""
    charity_project = await charityproject_crud.get_charityproject_by_name(
        charityproject_name=charity_project_name,
        session=session
    )
    if charity_project is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Проект с таким именем уже существует!'
        )


async def check_charityproject_before_delete(
        charity_project_id: int,
        session: AsyncSession
) -> CharityProject:
    """Проверка инвестиций."""
    charity_project = await check_charityproject_exists(
        charity_project_id=charity_project_id, session=session
    )
    if charity_project.invested_amount > 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='В проект были внесены средства, не подлежит удалению!'
        )
    return charity_project


async def check_charityproject_closed(project: CharityProject) -> None:
    """Проверка состояния проекта."""
    if project.fully_invested:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Закрытый проект нельзя редактировать!'
        )


async def check_correct_full_amount_for_update(
        project_id: int,
        session: AsyncSession,
        full_amount_to_update: int
):
    """Проверка возможности для редактирования проекта."""
    charity_project = await check_charityproject_exists(
        charity_project_id=project_id, session=session
    )
    if charity_project.invested_amount > full_amount_to_update:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail='Сумма проекта не может быть меньше внесённой'
        )
