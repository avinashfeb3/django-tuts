from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("Hello, Shop!")

def product(request):
    return HttpResponse("Shop Product Page")