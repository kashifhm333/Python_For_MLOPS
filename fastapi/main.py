from fastapi import FastAPI, HTTPException, Path, Query
import json

app = FastAPI()

@app.get("/")
def greet():
    return {"Hi, Myself Kashif Hussain"}


@app.get("/hello")
def hello():
    return {"Hello"}


def get_data():
    with open("students.json","r") as file:
        return json.load(file)



@app.get('/students')
def students():
    return get_data()


@app.get("/student/{student_id}")
def get_student_id(student_id : str = Path(...,description="The ID of the Student",
                                        example="S001")):
    data = get_data()
    if student_id not in data:
        raise HTTPException(
            status_code=404,
            detail= f"Student with id '{student_id}' is not found"
        )
    return data[student_id]

@app.get("/filter")
def filter(
    course: str = Query(
        None,
        description="Show only students in this course",
        examples=["python"]
    )
):
    data = get_data()
    if course is None:
        return data
    filtered = {}
    for student_id, info in data.items():
        if info["course"].lower() == course.lower():
            filtered[student_id] = info
    return filtered