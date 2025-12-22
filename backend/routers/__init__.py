from fastapi import APIRouter
from .registration import router as register_router
from .login import router as login_router
from .logout import router as logout_router
from .flight_routers import router as flight_router
from .moderators_routers import router as moderator_router
from .me import router as me_router
router = APIRouter(prefix = "/api")
router.include_router(register_router)
router.include_router(login_router)
router.include_router(logout_router)
router.include_router(flight_router)
router.include_router(moderator_router)
router.include_router(me_router)