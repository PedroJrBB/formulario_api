from django.shortcuts import render, redirect
from django.utils import timezone
from django.http import HttpResponse
from django.core.paginator import Paginator
from .models import Registro
from .forms import RegistroForm
import datetime
import pandas as pd

def home(request):
    return render(request, 'core/home.html')

def registro(request):
    data_atual = timezone.now().date()
    mensagem = None
    registro_existente = None

    if request.method == 'POST':
        form = RegistroForm(request.POST)
        mci = request.POST.get('mci')
        descricao = request.POST.get('descricao')

        registro_existente = Registro.objects.filter(mci=mci, data=data_atual).first()

        if registro_existente and 'confirmar' not in request.POST:
            mensagem = f'Já existe um registro para o MCI {mci} nesta data. Descrição anterior: \'{registro_existente.descricao}\'. Deseja sobrescrever?'
        elif form.is_valid():
            if registro_existente:
                registro_existente.descricao = descricao
                registro_existente.save()
            else:
                form.save()
            return redirect('home')
    else:
        form = RegistroForm()
            
    return render(request, 'core/registro.html', {
            'form': form,
            'data_atual': data_atual,
            'mensagem': mensagem,
            'registro_existente': registro_existente
        })
 
def consulta(request):
    # Obter data selecionada ou usar hoje
    data_str = request.GET.get('data')
    if data_str:
        try:
            data_selecionada = datetime.datetime.strptime(data_str, '%d/%m/%Y').date()
        except ValueError:
            data_selecionada = timezone.now().date()
    else:
        data_selecionada = timezone.now().date()

    # Filtrar registros pela data
    registros = Registro.objects.filter(data=data_selecionada).order_by('id')

    # Paginar (100 por página)
    paginator = Paginator(registros, 100)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Exportar para Excel
    if 'exportar' in request.GET:
        df = pd.DataFrame(list(registros.values('data', 'mci', 'descricao')))
        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        response['Content-Disposition'] = 'attachment; filename=registros.xlsx'
        df.to_excel(response, index=False)
        return response

    return render(request, 'core/consulta.html', {
        'data_selecionada': data_selecionada.strftime('%d/%m/%Y'),
        'page_obj': page_obj
    })