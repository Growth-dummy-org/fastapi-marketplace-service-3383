from pydantic import BaseModel


class Marketplace(BaseModel):
    id: int
    name: str
    done: bool = False
    tags: str | None = None
