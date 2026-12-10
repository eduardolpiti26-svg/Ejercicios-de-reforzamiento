"""Ejercicio 5. Sistema de cálculo de nómina semanal"""

PAGO_HORA = 100
HORAS_NORMALES_MAX = 40
PORCENTAJE_DEDUCCION = 0.08


def mostrar_bienvenida():
    print("=" * 40)
    print("   SISTEMA DE NÓMINA SEMANAL")
    print("=" * 40)


def calcular_pago_normal(horas, pago_hora):
    if horas > HORAS_NORMALES_MAX:
        horas = HORAS_NORMALES_MAX
    return horas * pago_hora


def calcular_pago_extra(horas, pago_hora):
    if horas > HORAS_NORMALES_MAX:
        return (horas - HORAS_NORMALES_MAX) * pago_hora * 2
    return 0


def calcular_deduccion(pago_bruto):
    return pago_bruto * PORCENTAJE_DEDUCCION


def mostrar_nomina(nombre, horas, pago_normal, pago_extra,
                   pago_bruto, deduccion, pago_neto):
    print("\n------------- NÓMINA -------------")
    print(f"Empleado:        {nombre}")
    print(f"Horas trabajadas: {horas}")
    print(f"Pago normal:     ${pago_normal:,.2f}")
    print(f"Pago extra:      ${pago_extra:,.2f}")
    print(f"Pago bruto:      ${pago_bruto:,.2f}")
    print(f"Deducción (8%):  ${deduccion:,.2f}")
    print(f"Pago neto:       ${pago_neto:,.2f}")
    print("----------------------------------")


# Programa principal
mostrar_bienvenida()
nombre = input("Nombre del empleado: ")
horas = float(input("Horas trabajadas en la semana: "))

if horas < 0:
    print("Error: las horas no pueden ser negativas.")
else:
    pago_normal = calcular_pago_normal(horas, PAGO_HORA)
    pago_extra = calcular_pago_extra(horas, PAGO_HORA)
    pago_bruto = pago_normal + pago_extra
    deduccion = calcular_deduccion(pago_bruto)
    pago_neto = pago_bruto - deduccion
    mostrar_nomina(nombre, horas, pago_normal, pago_extra,
                   pago_bruto, deduccion, pago_neto)
