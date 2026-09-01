from django.shortcuts import render

class HomeView:
    @staticmethod
    def home(request):
        return render(request, 'home.html')