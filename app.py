import streamlit as st

# ============================================================
# Moda-Agent MVP — Panel Comercial B2B Textil (Avellaneda/Flores)
# ============================================================

st.set_page_config(
    page_title="Moda-Agent | Panel Mayorista",
    page_icon="🧵",
    layout="wide",
)

# ---------- Estado global ----------
if "catalogo" not in st.session_state:
    st.session_state.catalogo = []

# ---------- Estilos ----------
st.markdown("""
<style>
    .main-title { font-size: 2rem; font-weight: 700; margin-bottom: 0; }
    .subtitle { color: #6c757d; margin-top: 0; }
    div[data-testid="stMetricValue"] { font-size: 1.4rem; }
    .stTabs [data-baseweb="tab"] { font-size: 1rem; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">🧵 Moda-Agent</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Sistema agéntico para venta mayorista textil — Avellaneda / Flores</p>', unsafe_allow_html=True)
st.divider()

tab1, tab2, tab3 = st.tabs([
    "🎨 Generador de Prompts Visuales",
    "📦 Catálogo B2B",
    "📲 Mensajes Masivos WhatsApp",
])

# ============================================================
# MÓDULO 1 — Generador de prompts visuales anti-copyright
# ============================================================
with tab1:
    st.subheader("Generador de prompts para Midjourney / Stable Diffusion")
    st.caption("Genera prompts de diseño original, sin marcas ni logos, para evitar problemas de copyright.")

    col1, col2 = st.columns(2)
    with col1:
        prenda = st.selectbox(
            "Tipo de prenda",
            ["Remera oversize", "Buzo con capucha", "Campera de jean", "Vestido casual",
             "Pantalón cargo", "Pollera plisada", "Camisa de trabajo", "Top deportivo",
             "Blazer", "Short de verano"],
        )
        estilo = st.selectbox(
            "Estilo",
            ["Urbano / Streetwear", "Minimalista", "Boho chic", "Deportivo",
             "Elegante casual", "Vintage años 90", "Y2K", "Oversize relajado"],
        )
    with col2:
        paleta = st.selectbox(
            "Paleta de colores",
            ["Tierra (beige, terracota, marrón)", "Pasteles suaves", "Blanco y negro",
             "Neones vibrantes", "Tonos joya (esmeralda, borgoña)", "Azules denim",
             "Monocromo gris", "Colores tropicales"],
        )
        tejido = st.selectbox(
            "Tejido / Material",
            ["Algodón peinado", "Jersey de modal", "Denim rígido", "Frisa invisible",
             "Lino", "Gabardina", "Morley", "Fibrana estampada", "Rústico", "Piqué"],
        )

    detalles = st.text_input("Detalles adicionales (opcional)", placeholder="Ej: bolsillos frontales, cuello redondo, corte recto")

    if st.button("✨ Generar prompt", type="primary", key="btn_prompt"):
        extra = f", {detalles.strip()}" if detalles.strip() else ""
        prompt_es = (
            f"Fotografía profesional de producto de moda: {prenda.lower()} de {tejido.lower()}, "
            f"estilo {estilo.lower()}, paleta de colores {paleta.lower()}{extra}. "
            f"Diseño 100% original y genérico, sin logos, sin marcas registradas, sin estampas de personajes, "
            f"sin texto visible. Fondo neutro de estudio, iluminación suave, alta resolución, catálogo mayorista."
        )
        prompt_en = (
            f"Professional fashion product photography: {prenda.lower()} made of {tejido.lower()}, "
            f"{estilo.lower()} style, {paleta.lower()} color palette{extra}. "
            f"100% original generic design, no logos, no trademarks, no character prints, no visible text. "
            f"Neutral studio background, soft lighting, high resolution, wholesale catalog shot "
            f"--no logo, brand, watermark, text, celebrity"
        )
        st.success("Prompt generado. Copialo y pegalo en Midjourney o Stable Diffusion.")
        st.markdown("**Versión en inglés (recomendada para Midjourney/SD):**")
        st.code(prompt_en, language=None)
        st.markdown("**Versión en español (referencia interna):**")
        st.code(prompt_es, language=None)

# ============================================================
# MÓDULO 2 — Catálogo B2B
# ============================================================
with tab2:
    st.subheader("Creador de catálogo mayorista")
    st.caption("Cargá tus prendas. Los datos quedan guardados durante la sesión y alimentan el Módulo 3.")

    with st.form("form_producto", clear_on_submit=True):
        c1, c2, c3 = st.columns(3)
        with c1:
            nombre = st.text_input("Nombre del producto *", placeholder="Ej: Buzo oversize frisado")
            material = st.text_input("Material *", placeholder="Ej: Frisa premium 100% algodón")
        with c2:
            curva = st.text_input("Curva de talles *", placeholder="Ej: S al XXL / 1 al 5")
            precio = st.number_input("Precio mayorista (ARS) *", min_value=0.0, step=100.0, format="%.2f")
        with c3:
            minimo = st.number_input("Mínimo de compra (unidades) *", min_value=1, step=1, value=5)

        enviado = st.form_submit_button("➕ Agregar al catálogo", type="primary")

    if enviado:
        if not nombre.strip() or not material.strip() or not curva.strip() or precio <= 0:
            st.error("Completá todos los campos obligatorios con valores válidos.")
        else:
            st.session_state.catalogo.append({
                "Producto": nombre.strip(),
                "Material": material.strip(),
                "Curva de talles": curva.strip(),
                "Precio mayorista (ARS)": round(precio, 2),
                "Mínimo de compra": int(minimo),
            })
            st.success(f"'{nombre.strip()}' agregado al catálogo.")

    st.divider()

    if st.session_state.catalogo:
        st.markdown(f"### 📋 Catálogo actual ({len(st.session_state.catalogo)} productos)")
        st.dataframe(st.session_state.catalogo, use_container_width=True)

        cols = st.columns([1, 1, 4])
        with cols[0]:
            if st.button("🗑️ Vaciar catálogo"):
                st.session_state.catalogo = []
                st.rerun()
        with cols[1]:
            idx_opciones = [f"{i+1} — {p['Producto']}" for i, p in enumerate(st.session_state.catalogo)]
            a_borrar = st.selectbox("Eliminar producto", ["—"] + idx_opciones, label_visibility="collapsed")
            if a_borrar != "—":
                idx = int(a_borrar.split(" — ")[0]) - 1
                st.session_state.catalogo.pop(idx)
                st.rerun()
    else:
        st.info("El catálogo está vacío. Agregá tu primer producto con el formulario de arriba.")

# ============================================================
# MÓDULO 3 — Mensajes masivos WhatsApp B2B
# ============================================================
with tab3:
    st.subheader("Generador de mensajes masivos para WhatsApp")
    st.caption("Genera mensajes listos para copiar y enviar a tus clientes mayoristas, basados en el catálogo del Módulo 2.")

    if not st.session_state.catalogo:
        st.warning("⚠️ Primero cargá productos en la pestaña **Catálogo B2B**.")
    else:
        col1, col2 = st.columns(2)
        with col1:
            nombre_negocio = st.text_input("Nombre de tu negocio", placeholder="Ej: Textil Avellaneda Premium")
            tono = st.selectbox("Tono del mensaje", ["Comercial directo", "Cercano y amigable", "Urgencia / Oferta limitada"])
        with col2:
            productos_sel = st.multiselect(
                "Productos a incluir",
                [p["Producto"] for p in st.session_state.catalogo],
                default=[p["Producto"] for p in st.session_state.catalogo],
            )
            incluir_minimos = st.checkbox("Incluir mínimos de compra", value=True)

        cierre_extra = st.text_input("Dato de contacto / cierre (opcional)", placeholder="Ej: Local 45, Galería Avellaneda. Envíos a todo el país.")

        if st.button("📲 Generar mensaje", type="primary", key="btn_whatsapp"):
            if not productos_sel:
                st.error("Seleccioná al menos un producto.")
            else:
                seleccion = [p for p in st.session_state.catalogo if p["Producto"] in productos_sel]

                if tono == "Comercial directo":
                    apertura = f"Hola! Te comparto la lista mayorista actualizada de *{nombre_negocio or 'nuestro showroom'}* 👇"
                    cierre = "Respondé este mensaje para reservar tu pedido. Stock sujeto a disponibilidad."
                elif tono == "Cercano y amigable":
                    apertura = f"¡Hola! ¿Cómo estás? 😊 Te paso las novedades de *{nombre_negocio or 'nuestro showroom'}*, entraron cosas muy buenas:"
                    cierre = "Cualquier consulta escribime, te asesoro sin compromiso. ¡Que tengas un gran día!"
                else:
                    apertura = f"🔥 *ÚLTIMAS UNIDADES* — Lista mayorista de *{nombre_negocio or 'nuestro showroom'}*:"
                    cierre = "⏰ Precios válidos solo esta semana. Reservá ahora respondiendo este mensaje."

                lineas = []
                for p in seleccion:
                    linea = (
                        f"▪️ *{p['Producto']}* — {p['Material']}\n"
                        f"   Talles: {p['Curva de talles']} | Precio mayorista: ${p['Precio mayorista (ARS)']:,.0f}"
                    )
                    if incluir_minimos:
                        linea += f" | Mínimo: {p['Mínimo de compra']} u."
                    lineas.append(linea)

                partes = [apertura, "", "\n\n".join(lineas), "", cierre]
                if cierre_extra.strip():
                    partes.append(f"📍 {cierre_extra.strip()}")
                mensaje = "\n".join(partes)

                st.success("Mensaje generado. Copialo y pegalo en WhatsApp (difusión o grupos).")
                st.code(mensaje, language=None)
                st.caption("Tip: usá *Listas de difusión* de WhatsApp Business para enviarlo a todos tus clientes de una vez.")