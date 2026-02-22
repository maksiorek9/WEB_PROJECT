from django.shortcuts import render

def index(request):
    data = {
        'title' : "UI дизайн",
        'value': [ 'fds', 'gfd', 'dfs']
    }

    return render(request, 'main/index.html',data)

def about(request):
    return render(request, 'main/base.html')