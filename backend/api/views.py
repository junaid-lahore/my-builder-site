from rest_framework.response import Response
from rest_framework.decorators import api_view

# ✅ Simple GET API
@api_view(['GET'])
def welcome(request):
    return Response({"message": "Hello from Django API"})


# ✅ GET + POST API for items
items = []  # temporary list, DB ki jagah for testing

@api_view(['GET', 'POST'])
def items_list(request):
    data = ["Book", "Pen", "Perfume"]
    return Response(data)

    if request.method == 'POST':
        new_item = request.data.get("name")   # frontend se data lo
        if new_item:
            items.append(new_item)            # list me save karo
            return Response({"message": "Item added!", "items": items})
        else:
            return Response({"error": "Name is required"}, status=400)


# Create your views here.
