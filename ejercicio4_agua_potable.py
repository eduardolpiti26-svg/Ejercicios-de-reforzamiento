"""Ejercicio 4. Sistema de cobro del servicio de agua potable"""

CUOTA_FIJA = 30


def mostrar_bienvenida():
    print("=" * 40)
    print("  COMITÉ DE AGUA POTABLE - SIERRA GORDA")
    print("=" * 40)


def obtener_tarifa(consumo):
    if consumo <= 10:
        return 5
    elif consumo <= 20:
        return 8
    else:
        return 12


def calcular_importe(consumo, tarifa):
    return consumo * tarifa + CUOTA_FIJA


def mostrar_recibo(titular, consumo, tarifa, total):
    print("\n----------- RECIBO MENSUAL -----------")
    print(f"Titular:          {titular}")
    print(f"Consumo:          {consumo} m³")
    print(f"Tarifa aplicada:  ${tarifa} por m³")
    print(f"Cuota fija:       ${CUOTA_FIJA}")
    print(f"Total a pagar:    ${total}")
    print("--------------------------------------")


# Programa principal
mostrar_bienvenida()
titular = input("Nombre del titular: ")
consumo = float(input("Consumo del mes (m³): "))

if consumo < 0:
    print("Error: el consumo no puede ser negativo.")
else:
    tarifa = obtener_tarifa(consumo)
    total = calcular_importe(consumo, tarifa)
    mostrar_recibo(titular, consumo, tarifa, total)
