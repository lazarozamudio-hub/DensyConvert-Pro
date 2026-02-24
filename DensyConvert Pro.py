import streamlit as st
import pandas as pd
import plotly.express as px
from pint import UnitRegistry

# 1. Configuración de Marca
BRAND_NAME = "DensyConvert Pro"
PRIMARY_COLOR = "#2E86C1"  # Azul Profesional

st.set_page_config(
    page_title=BRAND_NAME, 
    page_icon="⚖️", 
    layout="wide"
)

# 2. Diccionarios de Sustancias por Categoría
CATEGORIAS = {
    "Cocina 🍯": {
        "Agua": 1.0, "Leche": 1.03, "Aceite": 0.92, 
        "Miel": 1.42, "Harina": 0.53, "Azúcar": 0.85, "Vino": 0.99
    },
    "Combustibles ⛽": {
        "Gasolina": 0.68, "Diésel": 0.85, "Biodiésel": 0.88, 
        "Queroseno": 0.81, "Etanol": 0.789
    },
    "Químicos/Otros 🧪": {
        "Mercurio": 13.53, "Glicerina": 1.26, "Acetona": 0.79, 
        "Jabón Líquido": 1.06
    }
}

# 3. CSS Personalizado para Branding
st.markdown(f"""
    <style>
    .main {{ background-color: #f4f7f9; }}
    .stButton>button {{
        background-color: {PRIMARY_COLOR};
        color: white;
        border-radius: 20px;
    }}
    .header-text {{
        color: {PRIMARY_COLOR};
        font-family: 'Helvetica Neue', sans-serif;
        font-weight: bold;
        text-align: center;
    }}
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.markdown(f"<h1 class='header-text'>{BRAND_NAME}</h1>", unsafe_allow_html=True)
st.caption("<p style='text-align: center;'>Precisión molecular en cada gota.</p>", unsafe_allow_html=True)

# --- SIDEBAR (Panel de Control) ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com", width=100)
    st.header("Configuración")
    
    categoria_sel = st.selectbox("Elige el sector:", list(CATEGORIAS.keys()))
    sustancias_dict = CATEGORIAS[categoria_sel]
    
    litros_input = st.number_input("Cantidad en Litros:", min_value=0.0, value=1.0, step=0.1)
    sustancia_sel = st.selectbox("Sustancia:", list(sustancias_dict.keys()))
    
    st.divider()
    st.write("**DensyConvert Pro v1.0**")

# --- LÓGICA DE CÁLCULO ---
ureg = UnitRegistry()
Q_ = ureg.Quantity

densidad_valor = sustancias_dict[sustancia_sel]
volumen = Q_(litros_input, ureg.liter)
densidad = Q_(densidad_valor, ureg.gram / ureg.milliliter)
masa_total = (volumen * densidad).to(ureg.gram)

# --- DASHBOARD PRINCIPAL ---
c1, c2, c3 = st.columns([1, 1, 1])

with c1:
    st.metric("Gramos Totales", f"{masa_total.magnitude:,.1f} g")
with c2:
    st.metric("Kilogramos", f"{masa_total.to(ureg.kg).magnitude:,.3f} kg")
with c3:
    st.metric("Densidad Ref.", f"{densidad_valor} g/cm³")

st.divider()

# --- VISUALIZACIÓN ---
col_graf, col_info = st.columns([2, 1])

with col_graf:
    st.subheader("Comparativa de Peso en el Sector")
    # Generar datos para la gráfica
    df_data = []
    for s, d in sustancias_dict.items():
        m = (volumen * Q_(d, ureg.g/ureg.ml)).to(ureg.g).magnitude
        df_data.append({"Sustancia": s, "Peso (g)": m})
    
    df = pd.DataFrame(df_data)
    fig = px.bar(df, x="Sustancia", y="Peso (g)", 
                 color="Peso (g)", 
                 color_continuous_scale="Blues")
    st.plotly_chart(fig, use_container_width=True)

with col_info:
    st.subheader("Ficha Técnica")
    st.info(f"""
    **Sustancia:** {sustancia_sel}  
    **Volumen:** {litros_input} L  
    **Masa aprox:** {masa_total.magnitude:,.2f} g  
    
    *Nota: Los valores pueden variar según la temperatura ambiente (estándar 20°C).*
    """)
    if st.button("Generar Reporte PDF (Simulado)"):
        st.toast("Generando documento...", icon="📄")

# --- FOOTER ---
st.markdown("---")
st.markdown("<p style='text-align: center; color: gray;'>DensyConvert Pro | Powered by Pint & Streamlit</p>", unsafe_allow_html=True)
