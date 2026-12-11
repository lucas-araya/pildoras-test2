import streamlit as st
# cambi o de rama 6
st.title("Conversor de temperatura")

modo = st.radio("Convertir de:", ["Celsius a Fahrenheit", "Fahrenheit a Celsius"])

valor = st.number_input("Valor")

if modo == "Celsius a Fahrenheit":

    resultado = valor * 9 / 5 + 32
    st.success(f"**{round(resultado, 2)} °F**")
    st.caption(f"{valor} °C convertidos a Fahrenheit")
else:
    resultado = (valor - 32) * 5 / 9
    st.success(f"**{round(resultado, 2)} °C**")
    st.caption(f"{valor} °F convertidos a Celsius")

st.caption("Creado con Streamlit - conversor de temperatura")
# comentario de agregar cosas
