from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("Hello, Blog!")

def about(request):
    return HttpResponse("About the Blog")