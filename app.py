import streamlit as st

# 🌼 Catálogo precargado de flores
flores_base = {
    "Rosa": 30,
    "Lisianthus": 40,
    "Clavel": 20,
    "Margarita": 20,
    "Mini rosa": 35,
    "Tulipan": 100,
    "Hortencia": 200,
    "Gerbera": 40,
    "Mini gerbera": 45,
    "Ranunculos": 120,
    "Anemona": 120,
    "Delphinum": 75,
    "Perrito": 25,
    "Roxana": 30,
    "Eucalipto": 10,
    "Miller": 25,
    "Encaje": 30,
    "Escabriosa": 30,
    "Craspedia": 30,
    "Girasol": 75,
    "Rosa Inglesa": 75,
    "Rosa Ohara": 35
}

# 🧠 Inicializar catálogo en sesión
if "catalogo" not in st.session_state:
    st.session_state.catalogo = {
        nombre: {"descripcion": "Flor fresca", "precio": precio}
        for nombre, precio in flores_base.items()
    }

# 🖥️ Título principal
st.title("🌸 Catálogo de Flores y Cotizaciones")

# ➕ Sección para agregar nuevos productos
st.header("Agregar nuevo producto")
nombre = st.text_input("Nombre del ramo/arreglo")
descripcion = st.text_area("Descripción")
precio = st.number_input("Precio (MXN)", min_value=0.0, format="%.2f")

if st.button("Agregar al catálogo"):
    if nombre and descripcion and precio > 0:
        st.session_state.catalogo[nombre] = {"descripcion": descripcion, "precio": precio}
        st.success(f"✅ '{nombre}' agregado correctamente.")
    else:
        st.error("⚠️ Completa todos los campos correctamente.")

# 📘 Mostrar catálogo actual
st.header("Catálogo actual")
if st.session_state.catalogo:
    for nombre, datos in st.session_state.catalogo.items():
        st.subheader(nombre)
        st.write(datos["descripcion"])
        st.write(f"💰 Precio: ${datos['precio']:.2f} MXN")
else:
    st.info("El catálogo está vacío.")

# 🧾 Generar cotización
st.header("Generar cotización")
productos = list(st.session_state.catalogo.keys())
seleccion = st.multiselect("Selecciona productos", productos)

total = 0
if seleccion:
    st.subheader("Detalle de cotización")
    for producto in seleccion:
        cantidad = st.number_input(f"Cantidad de '{producto}'", min_value=1, key=producto)
        precio_unitario = st.session_state.catalogo[producto]["precio"]
        subtotal = cantidad * precio_unitario
        st.write(f"{cantidad} x {producto} = ${subtotal:.2f} MXN")
        total += subtotal
    st.markdown(f"### 💰 Total: ${total:.2f} MXN")
