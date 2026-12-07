from fastapi import APIRouter
from services.job import get_job
from typing import Optional

router = APIRouter(prefix="/jobs")

@router.get("/")
def get_jobs(city: Optional[str] = None, role: Optional[str] = None, fresherFlag: bool = True):
    return get_job(city=city, role=role, fresherFlag=fresherFlag)