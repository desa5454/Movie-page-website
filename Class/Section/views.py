from django.shortcuts import redirect, render
from django.shortcuts import render, get_object_or_404
from Section.models import Movie,Review,Genre
# Create your views here.
def home(request):
    list=Movie.objects.all()
    catagory = Genre.objects.all()

    return render(request, 'home.html', {'call': list, 'genres': catagory})


def movie_detail(request, id):

    movie = Movie.objects.get(id=id)
    reviews = Review.objects.filter(movie=movie)

    
    if request.method == "POST":
        username = request.POST['username']
        rating = request.POST['rating']
        comment = request.POST['comment']

        Review.objects.create(
            movie=movie,
            username=username,
            rating=rating,
            comment=comment
        )

    return render(request, 'movie_detail.html', {
        'movie': movie,
        'reviews': reviews
    })



def catagory(request, genre_id):
    genre = get_object_or_404(Genre, id=genre_id)
    movies = Movie.objects.filter(genre=genre)
    return render(request, 'catagory.html', {
        'genre': genre,
        'movies': movies
    })


def admins(request):
    return render(request,'admins.html') 


def movie_edit(request):
    genres = Genre.objects.all()
    movies = Movie.objects.all()
    edit_movie = None

    # DELETE
    if request.method == "POST" and "delete_id" in request.POST:
        Movie.objects.get(id=request.POST["delete_id"]).delete()
        return redirect('movie_edit_url')

    # CREATE or UPDATE
    if request.method == "POST" and "save_movie" in request.POST:
        movie_id = request.POST.get("movie_id")

        if movie_id:  # UPDATE
            movie = Movie.objects.get(id=movie_id)
        else:  # CREATE
            movie = Movie()

        movie.Title = request.POST["title"]
        movie.description = request.POST["description"]
        movie.year = request.POST["year"]
        movie.genre_id = request.POST["genre"]

        if request.FILES.get("poster"):
            movie.poster = request.FILES.get("poster")

        movie.save()
        return redirect('movie_edit_url')

    # EDIT (Load movie into form)
    if request.method == "GET" and "edit" in request.GET:
        edit_movie = Movie.objects.get(id=request.GET["edit"])

    return render(request, "movie_edit.html", {
        "movies": movies,
        "genres": genres,
        "edit_movie": edit_movie
    })


def genre_edit(request):
    genres = Genre.objects.all()
    edit_genre = None
    error = None

    # DELETE
    if request.method == "POST" and "delete_id" in request.POST:
        genre = Genre.objects.get(id=request.POST["delete_id"])

        if Movie.objects.filter(genre=genre).exists():
            error = "You cannot delete this genre because it has movies."
        else:
            genre.delete()
            return redirect('genre_edit_url')

    # CREATE or UPDATE
    if request.method == "POST" and "save_genre" in request.POST:
        genre_id = request.POST.get("genre_id")

        if genre_id:
            genre = Genre.objects.get(id=genre_id)
        else:
            genre = Genre()

        genre.name = request.POST["name"]
        genre.save()
        return redirect('genre_edit_url')

    # EDIT
    if request.method == "GET" and "edit" in request.GET:
        edit_genre = Genre.objects.get(id=request.GET["edit"])

    return render(request, "genre_edit.html", {
        "genres": genres,
        "edit_genre": edit_genre,
        "error": error
    })
