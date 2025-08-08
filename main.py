from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import Person

Base.metadata.create_all(bind=engine)

app = FastAPI()

# DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/add")
def add_person(name: str, db: Session = Depends(get_db)):
    person = Person(name=name)
    db.add(person)
    db.commit()
    db.refresh(person)
    return {"message": f"{name} qo'shildi", "id": person.id}

@app.get("/list")
def list_people(db: Session = Depends(get_db)):
    people = db.query(Person).all()
    return [{"id": p.id, "name": p.name} for p in people]
