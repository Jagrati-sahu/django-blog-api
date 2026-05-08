from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import BlogPost
from .serializers import BlogPostSerializer,RegisterSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes


@api_view(['GET','POST'])
@permission_classes([IsAuthenticated])
def home(request):
    if request.method=='GET':
        posts=BlogPost.objects.all()
        serializer=BlogPostSerializer(posts, many=True)
        return Response(serializer.data)
    elif request.method =='POST':
        serializer=BlogPostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['PUT'])
def updateblog(request, pk):
    try:
        post=BlogPost.objects.get(pk=pk)
    except BlogPost.DoesNotExist:
        return Response({'error':'Post not found'},status=status.HTTP_404_NOT_FOUND)
    
    serializer=BlogPostSerializer(post, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def postdel(request,pk):
    try:
        post = BlogPost.objects.get(pk=pk)
    except BlogPost.DoesNotExist:
        return Response({'error': 'Post does not exist'},status=status.HTTP_404_NOT_FOUND)
    
    post.delete()
    return Response({'message': 'Post deleted successfully'}, status=status.HTTP_204_NO_CONTENT)


@api_view(['GET'])
@permission_classes([IsAuthenticated])

def singlepost(request,pk):
    try:
        post=BlogPost.objects.get(pk=pk)
    except BlogPost.DoesNotExist:
        return Response(
            {'error':'Post not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    serializer= BlogPostSerializer(post)
    return  Response(serializer.data)
    
@api_view(['POST'])
def register(request):
    serializer= RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)