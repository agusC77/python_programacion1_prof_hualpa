# actividad 6: calificacion final
nota_parcial1 = int(input("ingrese la primera nota: "))
nota_parcial2 = int(input("ingrese la segunda nota: "))
nota_parcial3 = int(input("ingrese la tercera nota: "))
prom_parciales = (nota_parcial1 + nota_parcial2 + nota_parcial3) / 3
porcentaje_parciales = (prom_parciales/100) * 55
examen_final = int(input("ingrese la nota del examen final: "))
porcentaje_final = (examen_final / 100) * 30
tp_final = int(input("ingrese la notadel tp final: "))
porcentaje_tp_final = (tp_final / 100) * 15
calificacion = porcentaje_parciales + porcentaje_final + porcentaje_tp_final
if calificacion >= 9 and calificacion <=10:
    print("excelente")
elif calificacion >= 6 and calificacion < 9:
    print("aprobado")
elif calificacion < 6 and calificacion > 0:
    print("reprobado")
else:
    print("note ingresadas erronea")

#actividad 7: conversion de divisas

monto_dolares = float(input ("ingrese un monto de dinero en dolares: "))
monto_pesos_arg = monto_dolares * 1334.01
print(f"el monto de {monto_dolares} dolares,en pesos argentinos es: {monto_pesos_arg}")
monto_pesos_col = monto_dolares * 4029.35
print(f"el monto de {monto_dolares} dolares,en pesos colombianos es: {monto_pesos_col}")
monto_euros = monto_dolares * 0.86
print(f"el monto de {monto_dolares} dolares,en euros es: {monto_euros}")

# actividad 8: viaje en auto

distancia= float(input("ingrese la distancia a recorrer en kilometros: "))
precio_gasolina = float(input("ingrese el precio de la gasolina: "))
litros_usados = 0
distancia_total = distancia
while distancia > 100:
    distancia = distancia - 100
    litros_usados = litros_usados + 8

if distancia > 0 and distancia < 100:
    litros_por_km = (distancia * 8) / 100
    litros_usados = litros_usados + litros_por_km

costo_viaje = litros_usados * precio_gasolina
horas_viaje = distancia_total / 90
print(f"se usaron {litros_usados} litros de gasolina")
print(f"el costo del viaje es: {costo_viaje}")
print(f"el viaje va a durar {horas_viaje} horas")

# actividad 9
monto = float(input("Ingrese el monto solicitado del préstamo: "))
interes_mensual = 2/100
monto_total = monto * (1 + interes_mensual) ** 12
cuota_mensual = monto_total / 12
print(f"El monto total a devolver es: ${monto_total:.2f}")
print(f"El valor de cada cuota mensual es: ${cuota_mensual:.2f}")