from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from home.models import Author, Book
from.serializers import AuthorSerializer, BookSerializer

class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer


class Bookviewset(viewsets.ModelViewSet):
    queryset=Book.objects.all()
    serializer_class= BookSerializer