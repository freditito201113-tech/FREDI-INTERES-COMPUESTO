import streamlit as st

st.set_page_config(page_title="Calculadora de Interés Compuesto", page_icon="📈")

st.title("📈 Calculadora de Interés Compuesto")

# Entradas
capital = st.number_input("💵 Capital inicial (C):", min_value=0.0, step=100.0)
tasa = st.number_input("📊 Tasa de interés anual (%) (r):", min_value=0.0, step=0.1)
tiempo = st.number_input("⏳ Tiempo (años) (t):", min_value=0.0, step=1.0)

if st.button("Calcular"):
    monto = capital * (1 + tasa/100) ** tiempo
    interes = monto - capital
    
    st.success(f"📊 Interés ganado (I) = {interes:.2f}")
    st.info(f"💵 Monto total (M) = {monto:.2f}")
