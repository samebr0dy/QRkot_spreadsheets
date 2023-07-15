from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.validators import (check_charityproject_before_delete,
                                check_charityproject_closed,
                                check_charityproject_exists,
                                check_charityproject_unique_name,
                                check_correct_full_amount_for_update)
from app.core.db import get_async_session
from app.core.user import current_superuser
from app.crud import charityproject_crud
from app.schemas import (CharityProjectCreate, CharityProjectDB,
                         CharityProjectUpdate)
from app.services.fund import allocate_fund

router = APIRouter()


@router.get(
    '/',
    response_model=List[CharityProjectDB],
    response_model_exclude_none=True,
)
async def get_all_charity_projects(
        session: AsyncSession = Depends(get_async_session)
):
    """Для всех пользователей."""
    return await charityproject_crud.get_multi(session=session)


@router.post(
    '/',
    response_model=CharityProjectDB,
    response_model_exclude_none=True,
    dependencies=[Depends(current_superuser)],
)
async def create_charity_project(
        charityproject: CharityProjectCreate,
        session: AsyncSession = Depends(get_async_session)
):
    """Только для суперпользователей."""
    await check_charityproject_unique_name(
        charity_project_name=charityproject.name,
        session=session
    )
    new_charity_project = await charityproject_crud.create(
        obj_in=charityproject, session=session
    )
    await allocate_fund(new_charity_project, session=session)
    await session.refresh(new_charity_project)
    return new_charity_project


@router.delete(
    '/{project_id}',
    response_model=CharityProjectDB,
    dependencies=[Depends(current_superuser)],
)
async def delete_charity_project(
        project_id: int,
        session: AsyncSession = Depends(get_async_session)
):
    """Только для суперпользователей."""
    charity_project = await check_charityproject_before_delete(
        charity_project_id=project_id, session=session
    )
    deleted_charity_project = await charityproject_crud.delete(
        db_obj=charity_project, session=session
    )
    return deleted_charity_project


@router.patch(
    '/{project_id}',
    response_model=CharityProjectDB,
    dependencies=[Depends(current_superuser)],
)
async def partially_update_charity_project(
        project_id: int,
        object_in: CharityProjectUpdate,
        session: AsyncSession = Depends(get_async_session),
):
    """Только для суперпользователей."""
    charity_project = await check_charityproject_exists(
        project_id, session
    )
    await check_charityproject_closed(charity_project)

    if object_in.full_amount is not None:
        await check_correct_full_amount_for_update(
            project_id, session, object_in.full_amount
        )

    if object_in.name is not None:
        await check_charityproject_unique_name(
            object_in.name, session
        )

    charity_project = await charityproject_crud.update(
        charity_project, object_in, session
    )
    await allocate_fund(charity_project, session=session)
    return charity_project
