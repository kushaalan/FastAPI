from fastapi import FastAPI

app = FastAPI()

kannada_movies = [
    {
        "title": "K.G.F: Chapter 1",
        "hero": "Yash",
        "director": "Prashanth Neel",
        "heroine": "Srinidhi Shetty",
        "genre": "Action, Drama",
        "release_year": 2018,
        "music_director": "Ravi Basrur"
    },
    {
        "title": "K.G.F: Chapter 2",
        "hero": "Yash",
        "director": "Prashanth Neel",
        "heroine": "Srinidhi Shetty",
        "genre": "Action, Thriller",
        "release_year": 2022,
        "music_director": "Ravi Basrur"
    },
    {
        "title": "Kantara",
        "hero": "Rishab Shetty",
        "director": "Rishab Shetty",
        "heroine": "Sapthami Gowda",
        "genre": "Action, Drama, Thriller",
        "release_year": 2022,
        "music_director": "B. Ajaneesh Loknath"
    },
    {
        "title": "Vikrant Rona",
        "hero": "Sudeepa",
        "director": "Anup Bhandari",
        "heroine": "Neetha Ashok",
        "genre": "Fantasy, Action, Thriller",
        "release_year": 2022,
        "music_director": "B. Ajaneesh Loknath"
    },
    {
        "title": "Roberrt",
        "hero": "Darshan",
        "director": "Tharun Sudhir",
        "heroine": "Asha Bhat",
        "genre": "Action, Drama",
        "release_year": 2021,
        "music_director": "Arjun Janya"
    },
    {
        "title": "777 Charlie",
        "hero": "Rakshit Shetty",
        "director": "Kiranraj K",
        "heroine": "Sangeetha Sringeri",
        "genre": "Adventure, Drama",
        "release_year": 2022,
        "music_director": "Nobin Paul"
    },
    {
        "title": "Mungaru Male",
        "hero": "Ganesh",
        "director": "Yogaraj Bhat",
        "heroine": "Pooja Gandhi",
        "genre": "Romance, Drama",
        "release_year": 2006,
        "music_director": "Mano Murthy"
    }
]


@app.get("/")
def index():
    return {"message":"This is First FastAPI"}

@app.get("/movies")
def movie_list():
    return kannada_movies

