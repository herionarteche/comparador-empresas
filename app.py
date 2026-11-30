import pandas as pd
import streamlit as st

st.set_page_config(page_title="Comparador de empresas", layout="wide")
st.title("Comparador de empresas")
st.caption("Los datos iniciales son ficticios.")


def pedir_datos(letra, ejemplo):
    st.header(f"Empresa {letra}")
    nombre = st.text_input("Nombre", f"Empresa {letra}", key=f"nombre_{letra}")
    return {
        "nombre": nombre or f"Empresa {letra}",
        "ingresos": st.number_input("Ingresos (€)", min_value=1.0, value=ejemplo[0], key=f"ingresos_{letra}"),
        "operativo": st.number_input("Beneficio operativo (€)", value=ejemplo[1], key=f"operativo_{letra}"),
        "neto": st.number_input("Beneficio neto (€)", value=ejemplo[2], key=f"neto_{letra}"),
        "patrimonio": st.number_input("Patrimonio neto (€)", min_value=1.0, value=ejemplo[3], key=f"patrimonio_{letra}"),
        "deuda": st.number_input("Deuda financiera (€)", min_value=0.0, value=ejemplo[4], key=f"deuda_{letra}"),
    }


def calcular(e):
    return {
        "Margen operativo (%)": e["operativo"] / e["ingresos"] * 100,
        "Margen neto (%)": e["neto"] / e["ingresos"] * 100,
        "ROE (%)": e["neto"] / e["patrimonio"] * 100,
        "Deuda / Patrimonio": e["deuda"] / e["patrimonio"],
    }


col_a, col_b = st.columns(2)
with col_a:
    a = pedir_datos("A", [1000000.0, 180000.0, 120000.0, 600000.0, 300000.0])
with col_b:
    b = pedir_datos("B", [2500000.0, 300000.0, 200000.0, 800000.0, 900000.0])

nombre_a = a["nombre"]
nombre_b = b["nombre"]
if nombre_a == nombre_b:
    nombre_b = f"{nombre_b} (2)"

tabla = pd.DataFrame({nombre_a: calcular(a), nombre_b: calcular(b)})

st.header("Comparación")
st.table(tabla.style.format("{:.2f}"))

st.subheader("Rentabilidad (%)")
st.bar_chart(tabla.drop("Deuda / Patrimonio"), stack=False)
