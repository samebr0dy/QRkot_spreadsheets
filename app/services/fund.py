from datetime import datetime
from typing import Union

from sqlalchemy import false, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import CharityProject, Donation


async def all_opened_obj(
        model,
        session: AsyncSession,
):
    open_objs = await session.execute(
        select(model).where(
            model.fully_invested == false()
        ).order_by(model.create_date)
    )
    return open_objs.scalars().all()


async def close_open_object(obj: Union[CharityProject, Donation]):
    obj.fully_invested = True
    obj.close_date = datetime.now()


async def allocate_fund(
        obj: Union[CharityProject, Donation],
        session: AsyncSession,
):
    models = (CharityProject, Donation)
    model = models[isinstance(obj, CharityProject)]
    opened_objs = await all_opened_obj(model, session)
    funds_to_allocate = obj.full_amount

    for n_obj in opened_objs:
        amount = n_obj.full_amount - n_obj.invested_amount
        allocated_amount = min(amount, funds_to_allocate)
        n_obj.invested_amount += allocated_amount
        obj.invested_amount += allocated_amount
        funds_to_allocate -= allocated_amount

        if n_obj.full_amount == n_obj.invested_amount:
            await close_open_object(n_obj)

        if not funds_to_allocate:
            await close_open_object(obj)
            break
    await session.commit()
    await session.refresh(obj)
