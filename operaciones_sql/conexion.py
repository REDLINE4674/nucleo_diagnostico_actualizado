#Equipo 1
#Cruz Andrade Oscar Eduardo
#Contreras Pacheco Ever Adael
#Diaz Gonzalez Donovan Yanci
#Flores Hernandez Jose Manuel

#Seccion D02
#Calendario 2026B
"""Configuracion y conexion a PostgreSQL."""

import psycopg2


# Datos de conexion
HOST = "localhost"
DATABASE = "NucleoDeDiagnostico"
PORT = "5433"
USUARIO = "admin"
PASSWORD = "1234"


def conectar():
    conexion = psycopg2.connect(
        host=HOST,
        database=DATABASE,
        user=USUARIO,
        password=PASSWORD,
        port=PORT
    )
    return conexion
