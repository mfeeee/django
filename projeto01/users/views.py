from django.shortcuts import render, HttpResponse

# Página Inicial
def home(request):
     nomes = ['Ana', 'Bruno', 'Carlos', 'Diana', 'Eduardo']
     return render(request, 'users/home.html', {'nomes': nomes})

# Página Sobre
def sobre(request):
     equipe = ['Ana', 'Bruno', 'Carlos']
     return render(request, 'users/sobre.html', {'equipe': equipe})

# Página Contato
def contato(request):
     enviado = False
     if request.method == 'POST':
          enviado = True
     return render(request, 'users/contato.html', {'enviado': enviado})

def register(request):
     nome = 'mafe'
     return render(request, 'register.html', {'nome': nome})