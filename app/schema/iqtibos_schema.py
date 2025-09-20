from pydantic import BaseModel


class IqtiboslarBase(BaseModel):
    text: str
    author: str


class IqtiboslarCreate(IqtiboslarBase):
    pass


class IqtiboslarUpdate(IqtiboslarBase):
    pass


class IqtiboslarResponse(IqtiboslarBase):
    id: int