from misfunciones import calcular_total, aplicar_descuento
print( 'hola mundo')
print('welcome to the world of progaming')

#Ejemplo  de uso de las funciones
precio = 10
cantidad = 5
descuento = 0.2

total = calcular_total(precio, cantidad)
print(f'El total sin descuento es:{total}')

total_con_descuento = aplicar_descuento(total, descuento)
print(f'Total con descuentos: {total_con_descuento}')