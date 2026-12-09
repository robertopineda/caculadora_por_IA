"""Interfaz web con Streamlit para la calculadora de src/calculator.py."""

import streamlit as st

from src.calculator import add, divide, multiply, subtract

st.set_page_config(page_title="Calculadora", page_icon="🧮", layout="centered")

st.title("🧮 Calculadora")
st.write("Introduce dos números y elige una operación.")

col_a, col_b = st.columns(2)
with col_a:
    a = st.number_input("Primer número", value=0.0, format="%g")
with col_b:
    b = st.number_input("Segundo número", value=0.0, format="%g")

OPERACIONES = {
    "➕ Sumar": (add, "+"),
    "➖ Restar": (subtract, "−"),
    "✖️ Multiplicar": (multiply, "×"),
    "➗ Dividir": (divide, "÷"),
}

# El resultado se guarda en session_state para que no desaparezca
# cuando Streamlit vuelve a ejecutar el script (p. ej. al cambiar un número).
if "resultado" not in st.session_state:
    st.session_state.resultado = None
    st.session_state.error = None

botones = st.columns(len(OPERACIONES))
for col, (etiqueta, (funcion, simbolo)) in zip(botones, OPERACIONES.items()):
    if col.button(etiqueta, use_container_width=True):
        try:
            valor = funcion(a, b)
            st.session_state.resultado = f"{a:g} {simbolo} {b:g} = {valor:g}"
            st.session_state.error = None
        except ValueError:
            st.session_state.resultado = None
            st.session_state.error = (
                "No se puede dividir entre cero. "
                "Cambia el segundo número por un valor distinto de 0."
            )

st.divider()

if st.session_state.error:
    st.error(f"⚠️ {st.session_state.error}")
elif st.session_state.resultado:
    st.markdown(
        f"<div style='text-align:center; font-size:3.5rem; font-weight:700;'>"
        f"{st.session_state.resultado}</div>",
        unsafe_allow_html=True,
    )
else:
    st.info("Pulsa una operación para ver el resultado.")
