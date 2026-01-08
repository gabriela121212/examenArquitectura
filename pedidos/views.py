from django.shortcuts import render, redirect
from .models import Pedido, DetallePedido
from catalogo.models import Producto

def lista_pedidos(request):

    if request.method == "POST":
        # Crear pedido
        pedido = Pedido.objects.create(
            cliente=request.POST.get("cliente"),
            estado=request.POST.get("estado"),
            forma_pago=request.POST.get("forma_pago"),
            total=0
        )

        producto_ids = request.POST.getlist("producto")
        cantidades = request.POST.getlist("cantidad")

        total = 0

        for producto_id, cantidad in zip(producto_ids, cantidades):
            producto = Producto.objects.get(id=producto_id)
            cantidad = int(cantidad)

            subtotal = producto.precio * cantidad
            total += subtotal

            DetallePedido.objects.create(
                pedido=pedido,
                producto=producto,
                cantidad=cantidad
            )

            producto.stock -= cantidad
            producto.save()

        pedido.total = total
        pedido.save()

        return redirect("pedidos")

    pedidos = Pedido.objects.all()
    productos = Producto.objects.all()

    return render(request, "pedidos/listaPedidos.html", {
        "pedidos": pedidos,
        "productos": productos,
        "estados": Pedido.ESTADO_CHOICES
    })
