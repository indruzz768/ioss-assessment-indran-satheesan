from sqlalchemy.orm import Session
from . import models, schemas

def list_items(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Item).offset(skip).limit(limit).all()

def get_item(db: Session, item_id: int):
    return db.query(models.Item).filter(models.Item.id == item_id).first()

def create_item(db: Session, item: schemas.ItemCreate):
    obj = models.Item(name=item.name, description=item.description)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update_item(db: Session, item_id: int, payload: schemas.ItemUpdate):
    obj = get_item(db, item_id)
    if not obj:
        return None
    if payload.name is not None:
        obj.name = payload.name
    if payload.description is not None:
        obj.description = payload.description
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def delete_item(db: Session, item_id: int):
    obj = get_item(db, item_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
