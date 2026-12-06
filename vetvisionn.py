import base64
import os
import sys
import numpy as np
from PIL import Image
import streamlit as st
import tensorflow as tf


def iniciar_streamlit_si_no_esta_activo() -> None:
    """Lanza `streamlit run` automáticamente si el script se ejecuta con `python app.py`."""
    try:
        from streamlit.runtime.scriptrunner import get_script_run_ctx

        if get_script_run_ctx() is None:
            from streamlit.web import cli as stcli

            sys.argv = ["streamlit", "run", os.path.abspath(__file__)]
            sys.exit(stcli.main())
    except Exception:
        pass


iniciar_streamlit_si_no_esta_activo()

st.set_page_config(
    page_title="PawVision · Detector Visual",
    page_icon="✦",
    layout="wide",
)


@st.cache_data(show_spinner=False)
def obtener_imagen_base64(ruta_imagen: str) -> str:
    """Convierte una imagen a base64 y la guarda en caché para no repetirlo en cada recarga."""
    if not os.path.exists(ruta_imagen):
        return ""
    with open(ruta_imagen, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


RUTA_FONDO = "fonditoapp.jpg"
RUTA_PATITA = "patitacute.png"
RUTA_FLECHITA = "flechita.webp"
RUTA_CARGANDO = "cargandopink.jpg"
RUTA_CHIHUAHUA = "chihuahua.jpg"
RUTA_PERRITO = "perrito.jpg"

fondo_b64 = obtener_imagen_base64(RUTA_FONDO)
patita_b64 = obtener_imagen_base64(RUTA_PATITA)
flechita_b64 = obtener_imagen_base64(RUTA_FLECHITA)
cargando_b64 = obtener_imagen_base64(RUTA_CARGANDO)
chihuahua_b64 = obtener_imagen_base64(RUTA_CHIHUAHUA)
perrito_b64 = obtener_imagen_base64(RUTA_PERRITO)

PATITA_BLANCA_SVG = """
<svg width="24" height="24" viewBox="0 0 24 24" fill="#FFFFFF" xmlns="http://www.w3.org/2000/svg" style="vertical-align: middle; display: inline-block;">
    <ellipse cx="6.5" cy="7.5" rx="2.1" ry="2.8"/>
    <ellipse cx="11.2" cy="5.8" rx="2.1" ry="2.8"/>
    <ellipse cx="15.8" cy="7.5" rx="2.1" ry="2.8"/>
    <ellipse cx="18.8" cy="11.5" rx="1.8" ry="2.4"/>
    <path d="M12 11.2C8.8 11.2 6.2 13.5 6.2 16.4C6.2 18.6 8.2 19.8 10.2 19.2C11.3 18.9 12.7 18.9 13.8 19.2C15.8 19.8 17.8 18.6 17.8 16.4C17.8 13.5 15.2 11.2 12 11.2Z"/>
</svg>
"""

if fondo_b64:
    css_fondo_app = (
        'background-image: url("data:image/jpeg;base64,' + fondo_b64 + '") !important;'
        "background-size: cover !important;"
        "background-position: center bottom !important;"
        "background-repeat: no-repeat !important;"
        "background-attachment: scroll !important;"
    )
    css_fondo_sidebar = (
        "background-image: linear-gradient(rgba(249, 207, 224, 0.78), rgba(249, 207, 224, 0.78)), "
        'url("data:image/jpeg;base64,' + fondo_b64 + '") !important;'
        "background-size: cover !important;"
        "background-position: center bottom !important;"
        "background-repeat: no-repeat !important;"
    )
else:
    css_fondo_app = "background-color: #f9cfe0 !important;"
    css_fondo_sidebar = "background-color: #f9cfe0 !important;"

css_base = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;600;700&family=Pacifico&display=swap" rel="stylesheet">
<style>
    :root {
        --fuente-cute: 'Pacifico', 'Caveat', cursive;
    }

    .stApp,
    [data-testid="stSidebar"],
    [data-testid="stSidebar"] * {
        font-family: var(--fuente-cute) !important;
        color: #262626 !important;
    }

    .stApp p,
    .stApp div,
    .stApp span,
    .stApp label,
    .stApp li,
    .stApp h1,
    .stApp h2,
    .stApp h3,
    .stApp button,
    .stApp input {
        font-family: var(--fuente-cute) !important;
    }

    .material-icons,
    .material-symbols-outlined,
    [data-testid="stIconMaterial"] {
        font-family: 'Material Symbols Outlined', 'Material Icons' !important;
    }

    [data-testid="collapsedControl"],
    [data-testid="stSidebarCollapseButton"],
    [data-testid="stSidebarExpandButton"],
    button[kind="header"] {
        font-size: 0 !important;
        line-height: 0 !important;
        color: transparent !important;
        width: 46px !important;
        height: 46px !important;
        min-width: 46px !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        background-color: rgba(255, 198, 219, 0.95) !important;
        border: 2px solid #f08cb0 !important;
        border-radius: 14px !important;
        box-shadow: 0 4px 10px rgba(224, 86, 132, 0.2) !important;
        overflow: hidden !important;
        position: relative !important;
    }

    [data-testid="collapsedControl"] *,
    [data-testid="stSidebarCollapseButton"] *,
    [data-testid="stSidebarExpandButton"] *,
    button[kind="header"] *,
    [data-testid="stIconMaterial"] {
        font-size: 0 !important;
        line-height: 0 !important;
        color: transparent !important;
        opacity: 0 !important;
        width: 0 !important;
        height: 0 !important;
        overflow: hidden !important;
    }

    [data-testid="collapsedControl"]::after,
    [data-testid="stSidebarCollapseButton"]::after,
    [data-testid="stSidebarExpandButton"]::after,
    button[kind="header"]::after {
        content: "" !important;
        display: block !important;
        width: 28px !important;
        height: 28px !important;
        background-image: url("data:image/webp;base64,__FLECHITA_B64__") !important;
        background-size: contain !important;
        background-repeat: no-repeat !important;
        background-position: center !important;
        opacity: 1 !important;
    }

    .stApp {
        __FONDO_APP__
        font-size: 1.08rem;
    }

    [data-testid="stHeader"] {
        background-color: rgba(249, 207, 224, 0.65) !important;
        backdrop-filter: blur(4px);
        color: #262626 !important;
    }

    [data-testid="stSidebar"],
    [data-testid="stSidebar"] > div {
        __FONDO_SIDEBAR__
    }

    .block-container {
        background-color: rgba(255, 220, 233, 0.88) !important;
        backdrop-filter: blur(4px);
        border: 3px solid #f29bb9 !important;
        border-radius: 28px;
        padding: 2rem 2.4rem 2.6rem 2.4rem;
        margin-top: 1.5rem;
        margin-bottom: 2rem;
        max-width: 1080px;
        box-shadow: 0 12px 32px rgba(214, 110, 150, 0.24);
    }

    .banner-rosa {
        background: linear-gradient(135deg, rgba(255, 158, 187, 0.95) 0%, rgba(255, 194, 212, 0.95) 100%);
        border-radius: 22px;
        padding: 1.5rem 1.8rem;
        color: #262626 !important;
        margin-bottom: 1.4rem;
        border: 2px solid #f47aa0;
        box-shadow: inset 0 4px 10px rgba(255, 255, 255, 0.55), 0 6px 14px rgba(224, 86, 132, 0.18);
    }

    .banner-rosa h1,
    .banner-rosa div {
        color: #262626 !important;
        font-family: var(--fuente-cute) !important;
    }

    .banner-rosa h1 {
        font-size: 2.2rem !important;
        margin-bottom: 0.25rem !important;
        letter-spacing: 0.5px;
    }

    .ficha-rosa {
        background-color: rgba(255, 198, 219, 0.93) !important;
        border: 2px solid #f08cb0 !important;
        border-radius: 20px;
        padding: 0.95rem 1.15rem;
        margin-bottom: 0.85rem;
        color: #262626 !important;
        box-shadow: inset 0 3px 8px rgba(255, 255, 255, 0.45), 0 4px 10px rgba(224, 86, 132, 0.12);
    }

    .marco-patita {
        background-color: rgba(255, 214, 229, 0.92) !important;
        border: 2px solid #f08cb0 !important;
        border-radius: 22px;
        padding: 0.5rem;
        margin-bottom: 1.25rem;
        box-shadow: inset 0 3px 8px rgba(255, 255, 255, 0.55), 0 5px 14px rgba(224, 86, 132, 0.14);
    }

    .marco-patita img {
        width: 100%;
        max-height: 170px;
        object-fit: cover;
        border-radius: 16px;
        display: block;
    }

    .foto-extra-box {
        background-color: rgba(255, 212, 228, 0.94) !important;
        border: 2px solid #f08cb0 !important;
        border-radius: 20px;
        padding: 0.55rem;
        margin-bottom: 0.95rem;
        box-shadow: inset 0 3px 7px rgba(255, 255, 255, 0.55), 0 4px 10px rgba(224, 86, 132, 0.14);
    }

    .foto-extra-box img {
        width: 100%;
        max-height: 185px;
        object-fit: cover;
        border-radius: 15px;
        display: block;
    }

    .cargando-custom {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        background-color: rgba(255, 212, 228, 0.95);
        border: 2px solid #f08cb0;
        border-radius: 18px;
        padding: 0.7rem 1rem;
        margin-bottom: 0.9rem;
    }

    .cargando-custom img {
        width: 38px;
        height: 38px;
        border-radius: 50%;
        object-fit: cover;
        animation: girarCargando 1.6s linear infinite;
    }

    @keyframes girarCargando {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }

    div.stTextInput input,
    [data-testid="stFileUploaderDropzone"] {
        background-color: rgba(255, 230, 240, 0.96) !important;
        color: #262626 !important;
        border: 2px solid #ee82a8 !important;
        border-radius: 20px !important;
        box-shadow: inset 0 3px 7px rgba(255, 255, 255, 0.7), 0 4px 10px rgba(224, 86, 132, 0.12);
    }

    [data-testid="stFileUploaderDropzone"] button,
    div.stButton > button,
    .btn-galeria-movil {
        background: linear-gradient(180deg, #ff9ec4 0%, #ff79ad 52%, #f45e98 100%) !important;
        color: #262626 !important;
        border: 2px solid #e24c86 !important;
        border-radius: 24px !important;
        font-family: var(--fuente-cute) !important;
        font-size: 1.08rem !important;
        font-weight: 400 !important;
        letter-spacing: 0.4px;
        padding: 0.58rem 1.35rem !important;
        box-shadow:
            inset 0 4px 7px rgba(255, 255, 255, 0.78),
            inset 0 -5px 8px rgba(190, 42, 102, 0.28),
            0 6px 0 #d4427b,
            0 10px 16px rgba(212, 66, 123, 0.28) !important;
        transition: transform 0.12s ease, box-shadow 0.12s ease, filter 0.12s ease !important;
        cursor: pointer;
        display: inline-block;
        text-align: center;
    }

    [data-testid="stFileUploaderDropzone"] button:hover,
    div.stButton > button:hover,
    .btn-galeria-movil:hover {
        background: linear-gradient(180deg, #ffadd0 0%, #ff87b6 52%, #f86aa1 100%) !important;
        transform: translateY(-2px) !important;
    }

    [data-testid="stMetric"],
    [data-testid="stAlert"] {
        background: linear-gradient(180deg, rgba(255, 210, 227, 0.96) 0%, rgba(255, 184, 211, 0.96) 100%) !important;
        border: 2px solid #f08cb0 !important;
        border-radius: 20px !important;
        padding: 0.75rem 1rem !important;
        color: #262626 !important;
        box-shadow: inset 0 3px 7px rgba(255, 255, 255, 0.65), 0 5px 12px rgba(224, 86, 132, 0.15);
    }

    [data-testid="stProgress"] > div > div {
        border-radius: 999px !important;
        background-color: rgba(255, 232, 241, 0.9) !important;
        border: 1.5px solid #eb7ca4 !important;
    }

    [data-testid="stProgress"] > div > div > div {
        background: linear-gradient(180deg, #ff99c2 0%, #e05684 100%) !important;
        border-radius: 999px !important;
        box-shadow: inset 0 2px 4px rgba(255, 255, 255, 0.65);
    }

    @media (max-width: 768px) {
        .block-container {
            padding: 1.1rem 1rem 1.6rem 1rem !important;
            border-radius: 20px !important;
            margin-top: 0.6rem !important;
        }
        .banner-rosa h1 {
            font-size: 1.55rem !important;
        }
    }
</style>
"""

estilos_finales = (
    css_base.replace("__FONDO_APP__", css_fondo_app)
    .replace("__FONDO_SIDEBAR__", css_fondo_sidebar)
    .replace("__FLECHITA_B64__", flechita_b64)
)
st.markdown(estilos_finales, unsafe_allow_html=True)

INFO_CLASES = {
    "Piel sana": ("Baja", "Sin signos visibles relevantes; mantén observación habitual."),
    "Dermatitis / Alergia cutánea": ("Moderada", "Observa picazón o enrojecimiento; consulta si persiste."),
    "Tiña (Dermatofitosis)": ("Moderada", "Puede ser contagiosa; aísla la zona y acude al veterinario."),
    "Infección por ácaros / Sarna": ("Moderada-Alta", "Requiere valoración veterinaria para tratamiento específico."),
    "Conjuntivitis / Irritación ocular": ("Alta", "Los problemas oculares conviene revisarlos pronto."),
    "Herida o irritación superficial": ("Moderada-Alta", "Limpia con cuidado y revisa si hay sangrado o dolor."),
}
CLASES = list(INFO_CLASES.keys())
IMG_SIZE = (224, 224)
RUTA_MODELO_POR_DEFECTO = "modelo_mascotas.keras"


@st.cache_resource
def obtener_modelo(ruta_modelo: str):
    if ruta_modelo and os.path.exists(ruta_modelo):
        return tf.keras.models.load_model(ruta_modelo), True

    base = tf.keras.applications.MobileNetV2(
        input_shape=(IMG_SIZE[0], IMG_SIZE[1], 3),
        include_top=False,
        weights="imagenet",
        pooling="avg",
    )
    base.trainable = False
    salida = tf.keras.layers.Dense(len(CLASES), activation="softmax")(base.output)
    modelo = tf.keras.Model(inputs=base.input, outputs=salida)
    return modelo, False


def preparar_imagen(img: Image.Image) -> np.ndarray:
    img_rgb = img.convert("RGB").resize(IMG_SIZE)
    arr = tf.keras.utils.img_to_array(img_rgb)
    arr = tf.keras.applications.mobilenet_v2.preprocess_input(arr)
    return np.expand_dims(arr, axis=0)


def mostrar_cargando_personalizado(contenedor, texto: str = "Revisando la imagen...") -> None:
    if cargando_b64:
        contenedor.markdown(
            f"""
            <div class="cargando-custom">
                <img src="data:image/jpeg;base64,{cargando_b64}" alt="Cargando">
                <span>{texto}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        contenedor.markdown(
            f'<div class="cargando-custom"><span>{PATITA_BLANCA_SVG} {texto}</span></div>',
            unsafe_allow_html=True,
        )


with st.sidebar:
    st.markdown(f"### {PATITA_BLANCA_SVG} Tips para tu foto", unsafe_allow_html=True)
    if chihuahua_b64:
        st.markdown(
            f'<div class="foto-extra-box"><img src="data:image/jpeg;base64,{chihuahua_b64}" alt="Chihuahua"></div>',
            unsafe_allow_html=True,
        )
    st.markdown(
        """
        <div class="ficha-rosa">
            <b>ᴥ Buena luz:</b> foto clara y sin sombras duras.<br>
            <b>ฅ Enfoque:</b> acerca la cámara a la zona visible.<br>
            <b>♡ Sin filtros:</b> evita ediciones que alteren el color.
        </div>
        """,
        unsafe_allow_html=True,
    )

modelo, modelo_real = obtener_modelo(RUTA_MODELO_POR_DEFECTO)

st.markdown(
    f"""
    <div class="banner-rosa">
        <h1>ᴥ ฅ PawVision · Detector Visual {PATITA_BLANCA_SVG}</h1>
        <div>Apoyo visual con visión artificial para perritos y gatitos · Uso orientativo, no médico</div>
    </div>
    """,
    unsafe_allow_html=True,
)

if patita_b64:
    st.markdown(
        f'<div class="marco-patita"><img src="data:image/png;base64,{patita_b64}" alt="Patitas cute"></div>',
        unsafe_allow_html=True,
    )

col_izq, col_der = st.columns([1.05, 1.25], gap="large")

with col_izq:
    st.markdown(
        f'<div class="ficha-rosa"><b>{PATITA_BLANCA_SVG} Subir fotografía de tu mascota</b></div>',
        unsafe_allow_html=True,
    )

    # Selector enfocado en imágenes para dispositivos táctiles
    st.markdown(
        """
        <div style="margin-bottom: 0.6rem;">
            <label for="input_galeria_paw" class="btn-galeria-movil" style="width:100%;">
                ฅ Elegir foto (Galería / Imágenes)
            </label>
            <input id="input_galeria_paw" type="file" accept="image/*" style="display:none;"
                onchange="
                    const file = this.files[0];
                    if (!file) return;
                    const dt = new DataTransfer();
                    dt.items.add(file);
                    const stInput = window.parent.document.querySelector('[data-testid=\\'stFileUploaderDropzone\\'] input[type=\\'file\\']');
                    if (stInput) {
                        stInput.files = dt.files;
                        stInput.dispatchEvent(new Event('change', { bubbles: true }));
                    }
                ">
        </div>
        """,
        unsafe_allow_html=True,
    )

    foto = st.file_uploader(
        "Elige una imagen (JPG, PNG o WEBP)",
        type=["jpg", "jpeg", "png", "webp"],
        label_visibility="collapsed",
    )

    if foto is not None:
        imagen = Image.open(foto)
        st.image(imagen, caption="Vista previa de la foto", use_container_width=True)
        analizar = st.button("Analizar imagen", type="primary", use_container_width=True)
    else:
        analizar = False
        if perrito_b64:
            st.markdown(
                f'<div class="foto-extra-box"><img src="data:image/jpeg;base64,{perrito_b64}" alt="Perrito"></div>',
                unsafe_allow_html=True,
            )
        st.markdown(
            """
            <div class="ficha-rosa">
                <b>¿Qué puede detectar?</b><br>
                Piel sana, dermatitis, tiña, ácaros/sarna, conjuntivitis o heridas superficiales.
            </div>
            """,
            unsafe_allow_html=True,
        )

with col_der:
    st.markdown(
        f'<div class="ficha-rosa"><b>♡ Resultados orientativos {PATITA_BLANCA_SVG}</b></div>',
        unsafe_allow_html=True,
    )
    if foto is not None and analizar:
        estado_carga = st.empty()
        mostrar_cargando_personalizado(estado_carga, "Revisando la imagen...")
        lote = preparar_imagen(imagen)
        probs = modelo.predict(lote, verbose=0)[0]
        estado_carga.empty()

        idx = int(np.argmax(probs))
        clase_top = CLASES[idx]
        confianza_top = float(probs[idx]) * 100
        urgencia, nota = INFO_CLASES[clase_top]

        m1, m2 = st.columns(2)
        m1.metric("Resultado principal", clase_top, f"{confianza_top:.1f}%")
        m2.metric("Nivel de atención", urgencia)

        st.markdown(f'<div class="ficha-rosa"><b>Sugerencia:</b> {nota}</div>', unsafe_allow_html=True)

        for etiqueta, p in sorted(zip(CLASES, probs), key=lambda x: x[1], reverse=True):
            pct = float(p) * 100
            st.write(f"**{etiqueta}** — {pct:.1f}%")
            st.progress(min(max(float(p), 0.0), 1.0))
    else:
        st.write("Sube una foto de tu perrito o gatito y pulsa **Analizar imagen** para ver los porcentajes.")

