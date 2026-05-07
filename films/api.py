from datetime import date
from typing import List
from ninja import NinjaAPI, Schema
from django.shortcuts import get_object_or_404
from .models import *
from ninja import FilterSchema, FilterLookup
from typing import Annotated, Optional
from ninja import Query
from ninja import File, UploadedFile
from ninja.pagination import paginate, LimitOffsetPagination
from ninja import Router

router = Router(tags=["Films"])

class MediaIn(Schema):
    film_id: int
    media_type: str

class MediaOut(Schema):
    film_id: int
    media_type: str
    file: str | None = None

class PersonOut(Schema):
    id: int
    first_name: str
    last_name: str

class PersonIn(Schema):
    first_name: str
    last_name: str
    birthdate: date

class StudioOut(Schema):
    name: str

class FilmOut(Schema):
    id: int
    title: str
    studio: Optional[StudioOut] = None
    actors: List[PersonOut]
    directors: List[PersonOut]
    producers: List[PersonOut]
    media: List[MediaOut]
    reviews: List[ReviewOut]

class FilmIn(Schema):
    title: str
    studio_id: int
    actors_id: List[int]
    directors_id: List[int]
    producers_id: List[int]

class ReviewIn(Schema):
    film_id: int
    author_id: int
    text: str

class ReviewOut(Schema):
    id: int
    film_id: int
    author: PersonOut
    text: str

@router.post("/persons")
def create_person(request, payload: PersonIn):
    person = Person.objects.create(**payload.dict())
    return {"id": person.id}

@router.post("/film")
def create_film(request, payload: FilmIn):
    data = payload.dict()
    actors_id = data.pop('actors_id')
    directors_id = data.pop('directors_id')
    producers_id = data.pop('producers_id')
    film = Film.objects.create(**data)
    film.actors.add(*actors_id) 
    film.directors.add(*directors_id) 
    film.producers.add(*producers_id) 
    return {"id": film.id}

@router.get("/persons", response=List[PersonOut])
def list_persons(request):
    return Person.objects.all()

@router.post('/media')
def create_media(request, payload: MediaIn, file: File[UploadedFile] = None):
    media = Media.objects.create(**payload.dict())
    if file:
        media.file.save(file.name, file)
    return {'id': media.id}

@router.get('/film', response=List[FilmOut])
def list_film(request):
    films = Film.objects.all()
    return films

@router.post("/reviews", response=ReviewOut)
def create_review(request, payload: ReviewIn):
    review = Review.objects.create(film_id=payload.film_id,author_id=payload.author_id, text=payload.text)
    return review

@router.get("/reviews", response=List[ReviewOut])
def list_reviews(request):
    return Review.objects.all()

@router.get("/reviews/{review_id}", response=ReviewOut)
def get_review(request, review_id: int):
    review = get_object_or_404(Review, id=review_id)
    return review
