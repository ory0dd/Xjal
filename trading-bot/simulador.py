#!/usr/bin/env python3
"""Simulador en papel: compara DCA mensual contra cruce de medias moviles.

NO envia ordenes a ningun broker. Solo calcula que habria pasado con
reglas fijas y costos de operacion, usando precios historicos.

Uso:
  python3 simulador.py --csv precios.csv
  python3 simulador.py --demo            # datos sinteticos, solo para probar el script

El CSV debe tener columnas: date,close  (fecha AAAA-MM-DD, precio de cierre).
"""
import argparse
import csv
import random
from datetime import date, timedelta


def leer_precios(ruta):
    """Lee el CSV y devuelve lista de (fecha, precio) ordenada por fecha."""
    with open(ruta, newline="", encoding="utf-8") as f:
        filas = [(date.fromisoformat(r["date"]), float(r["close"])) for r in csv.DictReader(f)]
    filas.sort(key=lambda x: x[0])
    return filas


def precios_demo(dias=1500, semilla=7):
    """Caminata aleatoria sintetica. No representa ningun activo real."""
    rng = random.Random(semilla)
    fecha, precio, datos = date(2020, 1, 1), 100.0, []
    for _ in range(dias):
        if fecha.weekday() < 5:
            precio *= 1 + rng.gauss(0.0004, 0.012)
            datos.append((fecha, precio))
        fecha += timedelta(days=1)
    return datos


def simular(precios, estrategia, aporte=500.0, comision=0.0025, minimo=0.0, corta=20, larga=60):
    """Simula una estrategia.

    estrategia: "dca" (compra con todo el efectivo al inicio de cada mes)
                "cruce" (invertido cuando la media corta de los cierres previos
                         esta arriba de la larga; si no, en efectivo)
    Las senales usan solo cierres anteriores al dia de la operacion (sin ver el futuro).
    """
    efectivo = 0.0
    acciones = 0.0
    aportado = 0.0
    comisiones = 0.0
    operaciones = 0
    pico = 0.0
    peor_caida = 0.0
    mes_anterior = None
    cierres = []
    valor = 0.0

    for i, (fecha, precio) in enumerate(precios):
        cierres_previos = [p for _, p in precios[:i]]
        mes = (fecha.year, fecha.month)
        nuevo_mes = mes != mes_anterior
        if nuevo_mes:
            efectivo += aporte
            aportado += aporte
            mes_anterior = mes

        if estrategia == "dca":
            # Invierte todo el efectivo disponible y nunca vende.
            quiere_invertido = True
        elif estrategia == "cruce":
            if len(cierres_previos) >= larga:
                media_corta = sum(cierres_previos[-corta:]) / corta
                media_larga = sum(cierres_previos[-larga:]) / larga
                quiere_invertido = media_corta > media_larga
            else:
                quiere_invertido = False
        else:
            raise ValueError("estrategia desconocida: " + estrategia)

        if quiere_invertido and efectivo > 0:
            comision_op = max(minimo, efectivo * comision)
            comisiones += comision_op
            acciones += (efectivo - comision_op) / precio
            efectivo = 0.0
            operaciones += 1
        elif not quiere_invertido and acciones > 0:
            ingreso = acciones * precio
            comision_op = max(minimo, ingreso * comision)
            comisiones += comision_op
            efectivo = ingreso - comision_op
            acciones = 0.0
            operaciones += 1

        valor = efectivo + acciones * precio
        pico = max(pico, valor)
        if pico > 0:
            peor_caida = min(peor_caida, valor / pico - 1)

    rendimiento = (valor - aportado) / aportado if aportado else 0.0
    return {
        "estrategia": estrategia,
        "aportado": aportado,
        "valor_final": valor,
        "ganancia": valor - aportado,
        "rendimiento": rendimiento,
        "peor_caida": peor_caida,
        "operaciones": operaciones,
        "comisiones": comisiones,
    }


def imprimir(resultados):
    print(f"{'estrategia':<10}{'aportado':>12}{'valor final':>14}{'ganancia':>12}"
          f"{'rend.':>9}{'peor caida':>12}{'ops':>6}{'comisiones':>12}")
    for r in resultados:
        print(f"{r['estrategia']:<10}{r['aportado']:>12,.2f}{r['valor_final']:>14,.2f}"
              f"{r['ganancia']:>12,.2f}{r['rendimiento']:>8.1%}{r['peor_caida']:>12.1%}"
              f"{r['operaciones']:>6}{r['comisiones']:>12,.2f}")


def main():
    p = argparse.ArgumentParser(description="Simulador en papel. No opera en ningun broker.")
    p.add_argument("--csv", help="CSV con columnas date,close")
    p.add_argument("--demo", action="store_true", help="usar datos sinteticos")
    p.add_argument("--aporte", type=float, default=500.0, help="aportacion mensual")
    p.add_argument("--comision", type=float, default=0.0025, help="comision porcentual por operacion")
    p.add_argument("--minimo", type=float, default=0.0, help="comision minima por operacion")
    p.add_argument("--corta", type=int, default=20)
    p.add_argument("--larga", type=int, default=60)
    a = p.parse_args()

    if a.demo:
        precios = precios_demo()
        print("DATOS SINTETICOS: los resultados no dicen nada del mercado real.\n")
    elif a.csv:
        precios = leer_precios(a.csv)
    else:
        p.error("usa --csv o --demo")

    resultados = [
        simular(precios, "dca", a.aporte, a.comision, a.minimo, a.corta, a.larga),
        simular(precios, "cruce", a.aporte, a.comision, a.minimo, a.corta, a.larga),
    ]
    print(f"Periodo: {precios[0][0]} a {precios[-1][0]}  ({len(precios)} dias)")
    imprimir(resultados)


if __name__ == "__main__":
    main()
