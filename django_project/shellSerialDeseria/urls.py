from django.urls import path, include
from rest_framework.routers import DefaultRouter
from.views import AuthorViewSet, Bookviewset
from.deserialization_views import create_author


router = DefaultRouter()

router.register('authors', AuthorViewSet)
router.register('book', Bookviewset)

urlpatterns = [
    path('', include(router.urls)),

    #desterilization api

    path('deserialize-author', create_author),
]