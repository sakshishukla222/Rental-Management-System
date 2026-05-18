from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse
from .models import Property


def home(request):
    properties = Property.objects.all()
    return render(request, 'index.html')


# def property_list(request):
#     return HttpResponse("If you see this, the view is working!")
def property_list(request):
    # Fetch all available properties
    properties = Property.objects.filter(is_available=True)
    return render(request, 'property_list.html', {'properties': properties})

# def property_list(request):
#     properties = Property.objects.all()
#     return render(request, 'property_list.html', {'properties': properties})


def property_detail(request, pk):
    property = get_object_or_404(Property, pk=pk)
    return render(request, 'property_detail.html', {'property': property})


@login_required
def add_property(request):
    if request.user.role != 'owner':
        return redirect('property_list')
    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']
        price = request.POST['price']
        location = request.POST['location']
        property_type = request.POST['property_type']
        image = request.FILES.get('image')
        Property.objects.create(
            title=title,
            description=description,
            price=price,
            location=location,
            property_type=property_type,
            image=image,
            owner=request.user
        )
        return redirect('property_list')
    return render(request, 'add_property.html')
