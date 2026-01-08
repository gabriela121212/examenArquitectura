from django.shortcuts import render, redirect
from .models import Producto, Artesana

def lista_productos(request):

    if request.method == "POST":
        Producto.objects.create(
            nombre=request.POST.get("nombre"),
            tipo=request.POST.get("tipo"),
            diseno=request.POST.get("diseno"),
            materiales=request.POST.get("materiales"),
            precio=request.POST.get("precio"),
            stock=request.POST.get("stock"),
            artesana=Artesana.objects.get(id=request.POST.get("artesana"))
        )

        return redirect("productos")

    productos = Producto.objects.all()
    artesanas = Artesana.objects.all()

    return render(request, "catalogo/listaProductos.html", {
        "productos": productos,
        "artesanas": artesanas,
        "tipos": Producto.TIPO_CHOICES
    })
