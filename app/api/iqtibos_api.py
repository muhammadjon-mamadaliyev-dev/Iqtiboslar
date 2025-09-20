from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.base import get_db
from app.repo import iqtibos_repo
from app.schema.iqtibos_schema import IqtiboslarCreate, IqtiboslarResponse

router = APIRouter(prefix="/iqtibos", tags=["Iqtiboslar"])

@router.post("/post", response_model=IqtiboslarCreate)
def create_iqtibos(iqtibos: IqtiboslarCreate, db: Session = Depends(get_db)):
    return iqtibos_repo.create_iqtibos(db, iqtibos)

@router.get("/get", response_model=list[IqtiboslarResponse])
def get_all(db: Session = Depends(get_db)):
    return iqtibos_repo.get_all_iqtibos(db)

@router.get("/random", response_model=IqtiboslarResponse)
def get_random(db: Session = Depends(get_db)):
    result = iqtibos_repo.get_random_iqtibos(db)
    if not result:
        raise HTTPException(status_code=404, detail="Iqtibos topilmadi")
    return result

@router.get("/author/{author}", response_model=list[IqtiboslarResponse])
def get_by_author(author: str, db: Session = Depends(get_db)):
    return iqtibos_repo.get_by_author(db, author)

@router.delete("/{iqtibos_id}")
def delete(iqtibos_id: int, db: Session = Depends(get_db)):
    result = iqtibos_repo.delete_iqtibos(db, iqtibos_id)
    if not result:
        raise HTTPException(status_code=404, detail="Iqtibos topilmadi")
    return {"Iqtibos o‘chirildi"}

@router.put("/{iqtibos_id}", response_model=IqtiboslarResponse)
def update(iqtibos_id: int, new_data: IqtiboslarCreate, db: Session = Depends(get_db)):
    result = iqtibos_repo.update_iqtibos(db, iqtibos_id, new_data)
    if not result:
        raise HTTPException(status_code=404, detail="Iqtibos topilmadi")
    return result
