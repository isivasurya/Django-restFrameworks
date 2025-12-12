from django.shortcuts import get_object_or_404, render

from rest_framework.response import Response

from rest_framework.decorators import api_view

from restfwApp.models import *

from .serializers import *



@api_view(['GET'])
def getData(request):
    items = Item.objects.all()
    serializer =  ItemSerializer(items, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def addData(request):
    serializerData = ItemSerializer(data=request.data)
    if serializerData.is_valid():
        serializerData.save()

    return Response(serializerData.data)


@api_view(['PUT', 'PATCH'])
def updateData(request, pk):
    item = get_object_or_404(Item, id=pk)
    serializer = ItemSerializer(item, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)


@api_view(['DELETE'])
def deleteData(request, pk):
    item = get_object_or_404(Item, id=pk)
    item.delete()
    return Response({'message': 'Item deleted successfully'})