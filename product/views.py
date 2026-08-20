from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from .models import Product
from rest_framework.response import Response



# Create your views here.
@api_view(["POST"])        # buni yozganimizda tagidagi funksiya faqat post metodidan foydalan oladi
def product_create(request):
    title = request.data.get('title')
    desc = request.data.get('desc')
    price = request.data.get('price')

    Product.objects.create(
        title = title, 
        desc = desc, 
        price = price)

    # return Response(
    #     {
    #         'msg' : 'Product_created',
    #         'status' : status.HTTP_201_CREATED
    #     }
    # )         bunda status ichida chiqadi tashqarida 200 OK chiqaveradi


    return Response(
        {'msg' : 'Product_created'}, status  = status.HTTP_201_CREATED
    )  # bunda tashqarida 201 chiqadi, 200 chiqmidi


@api_view(["GET"])
def product_list(request):
    products = Product.objects.all()
    product_list = []

    for product in products:
        product_list.append({
            'id' : product.id,
            'title' : product.title,
            'price' : product.price,
            'desc' : product.desc,
        })

    return Response({
        'msg' : "Product list fetched succesfully",
        'count' : len(product_list),
        'products': product_list}, 
        status = status.HTTP_201_CREATED)
        
@api_view(['GET'])
def product_detail(request, id):
    try:
        product = Product.objects.get(id = id)
    except Product.DoesNotExist:
        return Response({'msg': "Product not found"},
                        status= status.HTTP_404_NOT_FOUND)


    product_data = {
            'id' : product.id,
            'title' : product.title,
            'price' : product.price,
            'desc' : product.desc,
        }

    return Response({
        'msg' : "Product detail fetched succesfully",
        'products': product_data}, 
        status = status.HTTP_200_OK)


