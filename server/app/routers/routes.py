from fastapi import APIRouter
from app.schemas.schema import promptschema
from app.controllers.answer import answer


router=APIRouter()

@router.get('/')
def testing():
    return {"status":"Backend working successfully"}

@router.post('/prompt')
def prompt_route(data : promptschema):

    return answer(data)
