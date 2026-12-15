from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from.serializers import AuthorSerializer

@api_view('POST')
def create_author(request):

    serializer = AuthorSerializer(data=request.data)

    if serializer.is_valid():
        author = serializer.save()

        return Response(
            AuthorSerializer(author).data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status = status.HTTP_400_BAD_REQUEST
    )