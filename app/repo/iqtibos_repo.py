from sqlalchemy.orm import Session
from app.models.iqtibos_model import Iqtiboslar
from app.schema.iqtibos_schema import IqtiboslarCreate
import random

def create_iqtibos(db: Session, iqtibos: IqtiboslarCreate):
    db_iqtibos = Iqtiboslar(text=iqtibos.text, author=iqtibos.author)
    db.add(db_iqtibos)
    db.commit()
    db.refresh(db_iqtibos)
    return db_iqtibos

def get_all_iqtibos(db: Session):
    return db.query(Iqtiboslar).all()

def get_random_iqtibos(db: Session):
    iqtiboslar = db.query(Iqtiboslar).all()
    return random.choice(iqtiboslar) if iqtiboslar else None

def get_by_author(db: Session, author: str):
    return db.query(Iqtiboslar).filter(Iqtiboslar.author.ilike(f"%{author}%")).all()

def delete_iqtibos(db: Session, iqtibos_id: int):
    iqtibos = db.query(Iqtiboslar).filter(Iqtiboslar.id == iqtibos_id).first()
    if iqtibos:
        db.delete(iqtibos)
        db.commit()
    return iqtibos

def update_iqtibos(db: Session, iqtibos_id: int, new_data: IqtiboslarCreate):
    iqtibos = db.query(Iqtiboslar).filter(Iqtiboslar.id == iqtibos_id).first()
    if not iqtibos:
        return None
    iqtibos.text = new_data.text
    iqtibos.author = new_data.author
    db.commit()
    db.refresh(iqtibos)
    return iqtibos
