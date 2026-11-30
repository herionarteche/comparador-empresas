import streamlit as st

st.title("Mi primera web de análisis")

nombre = st.text_input("Nombre de la empresa", "Empresa de ejemplo")
ingresos = st.number_input("Ingresos (€)", min_value=1.0, value=1000000.0)
beneficio = st.number_input("Beneficio neto (€)", value=120000.0)

margen = beneficio / ingresos * 100

st.metric(f"Margen neto de {nombre}", f"{margen:.1f} %")
st.write("De cada 100 € de ingresos, el beneficio neto es de", round(margen, 1), "€.")
