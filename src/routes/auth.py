from fastapi import APIRouter,status
from controller.auth import signup,login

router=APIRouter(prefix="/auth",tags=["Auth"])

router.add_api_route(
    '/signup',
    signup,
    methods=['POST'],
    status_code=status.HTTP_201_CREATED
)

router.add_api_route(
    '/login',
    login,
    methods=['POST']
)