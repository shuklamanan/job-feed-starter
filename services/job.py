from typing import Optional
from jobfeed.feed import load, search

def get_job(city: Optional[str] = None, role: Optional[str] = None, fresherFlag: bool = True):
    filtered_jobs = search(city=city, role_contains=role, fresher_only=fresherFlag)
    return filtered_jobs