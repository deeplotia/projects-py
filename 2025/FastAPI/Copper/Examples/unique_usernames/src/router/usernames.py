from fastapi import APIRouter

router = APIRouter(
    prefix = "/usernames"
)

@router.post("/deduplicate")
def deduplicate_usernames(usernames: list[str]):
    return sorted(set(usernames))
