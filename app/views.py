from django.shortcuts import render, redirect
from django.http import HttpResponse
from .db import fetchone
from .forms import PackageForm
from django.contrib import messages
from .hex_to_file import converter
import os
import logging


def index(request):
    form = PackageForm(request.POST or None)
    if request.method == 'POST':

        if form.is_valid():
            package_name = form.cleaned_data['package_name']
            logging.basicConfig(level=logging.INFO, filename="C:\\receipt_downloader\log.txt", filemode="w",
                    format="%(asctime)s %(levelname)s %(message)s")
            logging.info(f"получили запрос квитанции для пакета {package_name}")

            query = (
                """
                SELECT content
                FROM [doclines_roaming_tracing].[dbo].[received_transport_receipt] with (nolock)
                where outgoing_transport_package_id=(select id from outgoing_transport_package with(nolock) where name= %s)
                """
            )

            hex = fetchone(query, (package_name,))
            if not hex:
                logging.info(f"в системе отсутствует квитанция на пакет с именем: {package_name}")
                messages.error(request, 'в системе отсутствует квитанция на этот пакет')
                return redirect('index')

            logging.info(f"квитанция для пакета: {package_name} найдена, отдаю пользователю")
            filename = f"receipt.xml"
            converter(hex['content'], filename)

            with open(filename, 'rb') as file:
                response = HttpResponse(file.read(), content_type='application/xml')
                response['Content-Disposition'] = f'attachment; filename="{filename}"'

            os.remove(filename)
            return response

        else:
            messages.error(request, 'введено неправильное имя пакета.')

    return render(request, 'index.html', {'package_form': form})