from django.shortcuts import render, redirect
from .models import Evento, ProductoDestacado
from catalogo.models import Producto

def promocion(request):

    if request.method == "POST":

        if "crear_evento" in request.POST:
            Evento.objects.create(
                nombre=request.POST.get("nombre_evento"),
                lugar=request.POST.get("lugar"),
                fecha=request.POST.get("fecha")
            )
            return redirect("promocion")

        if "crear_destacado" in request.POST:
            ProductoDestacado.objects.create(
                producto=Producto.objects.get(id=request.POST.get("producto")),
                descripcion=request.POST.get("descripcion")
            )
            return redirect("promocion")

    eventos = Evento.objects.all()
    destacados = ProductoDestacado.objects.all()
    productos = Producto.objects.all()

    return render(request, "promocion/Promocion.html", {
        "eventos": eventos,
        "destacados": destacados,
        "productos": productos
    })
