# app.py (Streamlit)
import streamlit as st
from io import BytesIO
from qr_utils import build_qr_bytes

st.set_page_config(page_title="Gerador de QR Code", page_icon="🔗", layout="centered")
st.title("🔗 Gerador de QR Code (PNG)")

url = st.text_input("URL / Conteúdo", placeholder="https://exemplo.com")
col1, col2 = st.columns(2)
with col1:
    size = st.slider("Tamanho do módulo (box_size)", 4, 20, 10)
    border = st.slider("Borda (módulos)", 0, 10, 4)
with col2:
    ecc = st.selectbox("Correção de erro (ECC)", ["L","M","Q","H"], index=1)
    logo_scale = st.slider("Logo (escala relativa)", 0.05, 0.40, 0.20, step=0.01)

fg = st.color_picker("Cor (módulos)", "#000000")
bg = st.color_picker("Cor de fundo", "#FFFFFF")
logo_file = st.file_uploader("Logo opcional (PNG/JPG com transparência de preferência)", type=["png","jpg","jpeg"])

btn = st.button("Gerar QR")

if btn:
    if not url:
        st.error("Informe uma URL ou conteúdo!")
    else:
        logo_bytes = logo_file.read() if logo_file else None
        png = build_qr_bytes(url, size=size, border=border, ecc=ecc, fg=fg, bg=bg, logo_bytes=logo_bytes, logo_scale=logo_scale)
        st.image(png, caption="Prévia", use_column_width=True)
        st.download_button("Baixar PNG", data=png, file_name="qr.png", mime="image/png")
        st.success("QR gerado!")
