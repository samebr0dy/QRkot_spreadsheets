from fastapi import APIRouter

from app.api import endpoints

main_router = APIRouter()

main_router.include_router(
    endpoints.user_router,
    tags=["Users"],
)
main_router.include_router(
    endpoints.charity_router,
    prefix="/charity_project",
    tags=["Charity Project"],
)
main_router.include_router(
    endpoints.donation_router,
    prefix="/donation",
    tags=["Donations"],
)
main_router.include_router(
    endpoints.google_api_router,
    prefix='/google',
    tags=['Google']
)
