import streamlit as st

st.title("Analizador de empresas")

nombre = st.text_input("Nombre de la empresa", "Empresa de ejemplo")

st.header("Datos")
ingresos = st.number_input("Ingresos (€)", min_value=1.0, value=1000000.0)
beneficio_op = st.number_input("Beneficio operativo (€)", value=180000.0)
beneficio = st.number_input("Beneficio neto (€)", value=120000.0)
patrimonio = st.number_input("Patrimonio neto (€)", min_value=1.0, value=600000.0)
deuda = st.number_input("Deuda financiera (€)", min_value=0.0, value=300000.0)

margen_op = beneficio_op / ingresos * 100
margen_neto = beneficio / ingresos * 100
roe = beneficio / patrimonio * 100
deuda_patrimonio = deuda / patrimonio

st.header(f"Resultados de {nombre}")
col1, col2 = st.columns(2)
col1.metric("Margen operativo", f"{margen_op:.1f} %")
col2.metric("Margen neto", f"{margen_neto:.1f} %")
col1.metric("ROE", f"{roe:.1f} %")
col2.metric("Deuda / Patrimonio", f"{deuda_patrimonio:.2f}")

st.write(f"De cada 100 € de ingresos, el beneficio neto es de {margen_neto:.1f} €.")
