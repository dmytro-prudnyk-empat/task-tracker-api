from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .db import get_db
from .models import Task
from .schemas import TaskCreate, TaskUpdate, TaskOut

app = FastAPI()


@app.post("/tasks", response_model=TaskOut,status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, db: Session = Depends(get_db)):
    task = Task(
        title=payload.title, description=payload.description, is_done=payload.is_done
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


@app.put("/tasks/{task_id}", response_model=TaskOut, status_code=status.HTTP_200_OK)
def update_task(task_id: int, payload: TaskUpdate, db: Session = Depends(get_db)):
    task = db.get(Task, task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Task not found"
        )

    data = payload.model_dump(exclude_unset=True)

    for k, v in data.items():
        setattr(task, k, v)

    db.commit()
    db.refresh(task)

    return task

@app.get("/tasks", response_model=list[TaskOut], status_code=status.HTTP_200_OK)
def get_tasks(limit: int = 10, offset: int = 0, db: Session = Depends(get_db)):
    tasks = db.query(Task).order_by(Task.id).offset(offset).limit(limit).all()
    return tasks

@app.get("/tasks/{task_id}", response_model=TaskOut, status_code=status.HTTP_200_OK)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.get(Task, task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Task not found"
        )

    return task

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.get(Task, task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Task not found"
        )

    db.delete(task)
    db.commit()