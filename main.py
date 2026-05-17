from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models
import schemas
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/estudantes/", response_model=schemas.EstudanteResponse)
def criar_estudante(estudante: schemas.EstudanteCreate, db: Session = Depends(get_db)):
    db_estudante = models.Estudante(**estudante.model_dump())
    db.add(db_estudante)
    db.commit()
    db.refresh(db_estudante)
    return db_estudante

@app.get("/estudantes/", response_model=List[schemas.EstudanteResponse])
def listar_estudantes(db:Session = Depends(get_db)):
    estudantes = db.query(models.Estudante).all()
    return estudantes

@app.put("/estudantes/{estudante_id}", response_model=schemas.EstudanteResponse)
def atualizar_estudante(estudante_id: int, estudante: schemas.EstudanteCreate, db: Session = Depends(get_db)):
    db_estudante = db.query(models.Estudante).filter(models.Estudante.id == estudante_id).first()
    if not db_estudante:
        raise HTTPException(status_code=404, detail="Estudante não encontrado")
    for key, value in estudante.model_dump().items():
        setattr(db_estudante, key, value)
    db.commit()
    db.refresh(db_estudante)
    return db_estudante

@app.delete("/estudantes/{estudante_id}")
def deletar_estudante(estudante_id: int, db: Session = Depends(get_db)):
    db_estudante = db.query(models.Estudante).filter(models.Estudante.id == estudante_id).first()
    if not db_estudante:
        raise HTTPException(status_code=404, detail="Estudante não encontrado")
    db.delete(db_estudante)
    db.commit()
    return {"detail": "Estudante deletado com sucesso"}

@app.post("/matriculas/", response_model=schemas.MatriculaResponse)
def criar_matricula(matricula: schemas.MatriculaCreate, db: Session = Depends(get_db)):
    db_matricula = models.Matricula(**matricula.model_dump())
    db.add(db_matricula)
    db.commit()
    db.refresh(db_matricula)
    return db_matricula

@app.get("/matriculas/", response_model=List[schemas.MatriculaResponse])
def listar_matriculas(db: Session = Depends(get_db)):
    matriculas = db.query(models.Matricula).all()
    return matriculas

@app.put("/matriculas/{matricula_id}", response_model=schemas.MatriculaResponse)
def atualizar_matricula(matricula_id: int, matricula: schemas.MatriculaCreate, db: Session = Depends(get_db)):
    db_matricula = db.query(models.Matricula).filter(models.Matricula.id == matricula_id).first()
    if not db_matricula:
        raise HTTPException(status_code=404, detail="Matrícula não encontrada")
    for key, value in matricula.model_dump().items():
        setattr(db_matricula, key, value)
    db.commit()
    db.refresh(db_matricula)
    return db_matricula

@app.delete("/matriculas/{matricula_id}")
def deletar_matricula(matricula_id: int, db: Session = Depends(get_db)):
    db_matricula = db.query(models.Matricula).filter(models.Matricula.id == matricula_id).first()
    if not db_matricula:
        raise HTTPException(status_code=404, detail="Matrícula não encontrada")
    db.delete(db_matricula)
    db.commit()
    return {"detail": "Matrícula deletada com sucesso"}

app = app