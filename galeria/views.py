from django.shortcuts import render

def home(request): 
    return render(request, 'galeria/home.html')

def galeria_detail(request, id): 
    context = { 
        'galeria_id': id, 
        'galeria_title': f'Publicação Detalhada {id}', # Título de exemplo 
        'galeria_description': f'Esta é a descrição detalhada da publicação com ID {id}.' 
    } 
    return render(request, 'galeria/galeria_detail.html', context) 
