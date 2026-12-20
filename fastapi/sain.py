from fastapi import FastAPI, HTTPException, Path, Query
import json

app = FastAPI()

@app.get("/")
def greet():
    return {"i am kashif"}


def load_data():
    with open("students.json", "r") as file:
        return json.load(file)


@app.get("/info")
def info():
    load = load_data()
    return load



@app.get("/student/{student_id}")
def student(student_id : str = Path(..., description="The ID in important",
                                    example="S001")):
    data = load_data()
    if student_id not in data:
        raise HTTPException(
            status_code=404,
            detail="data not found"
        )
    return data[student_id]



@app.get("/filter")
def filter(
    course : str = Query(
        description=" put the value",
                                example="python")
    ):
    data = load_data()
    if course is None:
        return data
    filtered = {}
    for student_id, info in data.items():
        if info["course"].lower() == course.lower():
            filtered[student_id] = info
            
    return filtered
