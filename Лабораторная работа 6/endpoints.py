from http.client import responses

from fastapi import APIRouter
from fastapi.responses import HTMLResponse
import requests

router = APIRouter()


@router.get('/api/books')
def search(query: str):
    url = (f'https://www.googleapis.com/books/v1/volumes?q={query}'
           f'&fields=items(volumeInfo(title,authors,publishedDate,description))')
    response = requests.get(url)
    response_dict = response.json()
    return response_dict['items']


@router.get('/secret_cats')
def get_some_cats(limit: int = 5):
    url = f'https://api.thecatapi.com/v1/images/search?limit={limit}&api_key=YOUR_KEY_HERE'
    response = requests.get(url)
    response_arr = response.json()
    html_response_string = ''
    for d in response_arr:
        html_response_string += f'<a href="{d['url']}"><img src="{d['url']}" alt="cat" width=200/><a/>'
    return HTMLResponse(html_response_string, 200)
