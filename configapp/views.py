from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from configapp.models import Actor, Movie
from configapp.serializers import ActorSerializer, MovieSerializer


@swagger_auto_schema(
    method='get',
    responses={200: ActorSerializer(many=True)}
)
@swagger_auto_schema(
    method='post',
    request_body=ActorSerializer,
    responses={201: ActorSerializer()}
)
@api_view(['GET', 'POST'])
def actor_get_post(request):

    if request.method == 'GET':
        actors = Actor.objects.all()
        serializer = ActorSerializer(actors, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = ActorSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


@swagger_auto_schema(
    method='get',
    responses={200: MovieSerializer(many=True)}
)
@swagger_auto_schema(
    method='post',
    request_body=MovieSerializer,
    responses={201: MovieSerializer()}
)
@api_view(['GET', 'POST'])
def movie_get_post(request):

    if request.method == 'GET':
        movies = Movie.objects.all()
        serializer = MovieSerializer(movies, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = MovieSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)