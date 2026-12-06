import base64
import io
import os
import sys
import numpy as np
from PIL import Image, ImageOps
import streamlit as st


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
def obtener_imagen_base64(ruta_imagen: str, max_lado: int = 800, calidad: int = 75) -> str:
    """Comprime y convierte una imagen a base64 en caché para cargar rápido en PC y móvil."""
    if not ruta_imagen or not os.path.exists(ruta_imagen):
        return ""
    try:
        with Image.open(ruta_imagen) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            im.thumbnail((max_lado, max_lado))
            buf = io.BytesIO()
            im.save(buf, format="JPEG", quality=calidad, optimize=True)
            return base64.b64encode(buf.getvalue()).decode("utf-8")
    except Exception:
        return ""


fondo_b64 = obtener_imagen_base64("fonditoapp.jpg", max_lado=900, calidad=72)
patita_b64 = obtener_imagen_base64("patitacute.png", max_lado=700, calidad=75)
flechita_b64 = obtener_imagen_base64("flechita.webp", max_lado=120, calidad=80)
cargando_b64 = obtener_imagen_base64("cargandopink.jpg", max_lado=160, calidad=75)
chihuahua_b64 = obtener_imagen_base64("chihuahua.jpg", max_lado=500, calidad=75)
perrito_b64 = obtener_imagen_base64("perrito.jpg", max_lado=500, calidad=75)

PATITA_BLANCA_SVG = """
<svg width="24" height="24" viewBox="0 0 24 24" fill="#FFFFFF" xmlns="http://www.w3.org/2000/svg" style="vertical-align: middle; display: inline-block;">
    <ellipse cx="6.5" cy="7.5" rx="2.1" ry="2.8"/>
    <ellipse cx="11.2" cy="5.8" rx="2.1" ry="2.8"/>
    <ellipse cx="15.8" cy="7.5" rx="2.1" ry="2.8"/>
    <ellipse cx="18.8" cy="11.5" rx="1.8" ry="2.4"/>
    <path d="M12 11.2C8.8 11.2 6.2 13.5 6.2 16.4C6.2 18.6 8.2 19.8 10.2 19.2C11.3 18.9 12.7 18.9 13.8 19.2C15.8 19.8 17.8 18.6 17.8 16.4C17.8 13.5 15.2 11.2 12 11.2Z"/>
</svg>
"""

css_fondo_app = (
    f'background-image: url("data:image/jpeg;base64,{fondo_b64}") !important;'
    "background-size: cover !important;"
    "background-position: center !important;"
    "background-repeat: no-repeat !important;"
    if fondo_b64
    else "background-color: #f9cfe0 !important;"
)

css_fondo_sidebar = (
    "background-image: linear-gradient(rgba(249, 207, 224, 0.86), rgba(249, 207, 224, 0.86)), "
    f'url("data:image/jpeg;base64,{fondo_b64}") !important;'
    "background-size: cover !important;"
    "background-position: center !important;"
    "background-repeat: no-repeat !important;"
    if fondo_b64
    else "background-color: #f9cfe0 !important;"
)

estilo_icono_sidebar = (
    f'background-image: url("data:image/jpeg;base64,{flechita_b64}") !important;'
    "background-size: 24px 24px !important;"
    "background-repeat: no-repeat !important;"
    "background-position: center !important;"
    if flechita_b64
    else "background-image: none !important;"
)

contenido_after_sidebar = (
    'content: "" !important;'
    if flechita_b64
    else 'content: "☰" !important; font-size: 1.15rem !important; color: #262626 !important;'
)

st.markdown(
    f"""
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;600;700&family=Pacifico&display=swap" rel="stylesheet">
    <style>
        :root {{
            --fuente-cute: 'Pacifico', 'Caveat', cursive;
        }}

        .stApp,
        [data-testid="stSidebar"],
        [data-testid="stSidebar"] * {{
            font-family: var(--fuente-cute) !important;
            color: #262626 !important;
        }}

        .stApp {{
            {css_fondo_app}
            font-size: 1.05rem;
        }}

        [data-testid="stSidebar"],
        [data-testid="stSidebar"] > div {{
            {css_fondo_sidebar}
        }}

        /* Botón de barra lateral visible y funcional */
        [data-testid="collapsedControl"],
        [data-testid="stSidebarCollapseButton"],
        [data-testid="stSidebarExpandButton"] {{
            min-width: 44px !important;
            height: 44px !important;
            padding: 0 10px !important;
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            background-color: rgba(255, 198, 219, 0.96) !important;
            border: 2px solid #f08cb0 !important;
            border-radius: 14px !important;
            box-shadow: 0 4px 10px rgba(224, 86, 132, 0.2) !important;
        }}

        [data-testid="collapsedControl"] *,
        [data-testid="stSidebarCollapseButton"] *,
        [data-testid="stSidebarExpandButton"] *,
        [data-testid="stIconMaterial"] {{
            display: none !important;
        }}

        [data-testid="collapsedControl"]::after,
        [data-testid="stSidebarCollapseButton"]::after,
        [data-testid="stSidebarExpandButton"]::after {{
            {contenido_after_sidebar}
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            width: 24px !important;
            height: 24px !important;
            {estilo_icono_sidebar}
        }}

        .block-container {{
            background-color: rgba(255, 220, 233, 0.92) !important;
            border: 3px solid #f29bb9 !important;
            border-radius: 26px;
            padding: 1.8rem 2rem 2.2rem 2rem;
            margin-top: 1.2rem;
            margin-bottom: 1.8rem;
            max-width: 1080px;
            box-shadow: 0 12px 30px rgba(214, 110, 150, 0.22);
        }}

        .banner-rosa {{
            background: linear-gradient(135deg, rgba(255, 158, 187, 0.96) 0%, rgba(255, 194, 212, 0.96) 100%);
            border-radius: 20px;
            padding: 1.3rem 1.6rem;
            margin-bottom: 1.2rem;
            border: 2px solid #f47aa0;
        }}

        .banner-rosa h1 {{
            font-size: 2rem !important;
            margin-bottom: 0.25rem !important;
        }}

        .ficha-rosa {{
            background-color: rgba(255, 198, 219, 0.95) !important;
            border: 2px solid #f08cb0 !important;
            border-radius: 18px;
            padding: 0.9rem 1.1rem;
            margin-bottom: 0.85rem;
        }}

        .marco-patita img,
        .foto-extra-box img {{
            width: 100%;
            max-height: 175px;
            object-fit: cover;
            border-radius: 16px;
            display: block;
            margin-bottom: 0.9rem;
        }}

        [data-testid="stFileUploaderDropzone"] {{
            background-color: rgba(255, 230, 240, 0.96) !important;
            border: 2px solid #ee82a8 !important;
            border-radius: 18px !important;
            padding: 0.9rem !important;
        }}

        /* Asegura que los textos y botones del cargador sean legibles */
        [data-testid="stFileUploaderDropzone"] span,
        [data-testid="stFileUploaderDropzone"] small,
        [data-testid="stFileUploaderDropzone"] div,
        [data-testid="stFileUploaderDropzone"] button {{
            color: #262626 !important;
            opacity: 1 !important;
            visibility: visible !important;
        }}

        div.stButton > button,
        [data-testid="stFileUploaderDropzone"] button {{
            background: linear-gradient(180deg, #ff9ec4 0%, #ff79ad 52%, #f45e98 100%) !important;
            color: #262626 !important;
            border: 2px solid #e24c86 !important;
            border-radius: 20px !important;
            min-height: 42px !important;
            padding: 0.5rem 1.1rem !important;
            white-space: nowrap !important;
        }}

        .cargando-custom {{
            display: flex;
            align-items: center;
            gap: 0.7rem;
            background-color: rgba(255, 212, 228, 0.96);
            border: 2px solid #f08cb0;
            border-radius: 16px;
            padding: 0.65rem 0.95rem;
            margin-bottom: 0.85rem;
        }}

        .cargando-custom img {{
            width: 36px;
            height: 36px;
            border-radius: 50%;
            object-fit: cover;
        }}

        @media (max-width: 768px) {{
            .block-container {{
                padding: 1rem 0.95rem 1.5rem 0.95rem !important;
                border-radius: 20px !important;
                margin-top: 0.6rem !important;
                margin-bottom: 1rem !important;
            }}

            .banner-rosa {{
                padding: 1rem 1.1rem !important;
            }}

            .banner-rosa h1 {{
                font-size: 1.45rem !important;
            }}

            .marco-patita img,
            .foto-extra-box img {{
                max-height: 145px !important;
            }}
        }}
    </style>
    """,
    unsafe_allow_html=True,
)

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


@st.cache_resource(show_spinner=False)
def obtener_modelo(ruta_modelo: str):
    import tensorflow as tf

    if ruta_modelo and os.path.exists(ruta_modelo):
        modelo = tf.keras.models.load_model(ruta_modelo)
        return modelo, tf

    base = tf.keras.applications.MobileNetV2(
        input_shape=(IMG_SIZE[0], IMG_SIZE[1], 3),
        include_top=False,
        weights="imagenet",
        pooling="avg",
    )
    base.trainable = False
    salida = tf.keras.layers.Dense(len(CLASES), activation="softmax")(base.output)
    modelo = tf.keras.Model(inputs=base.input, outputs=salida)
    return modelo, tf


def cargar_imagen_segura(archivo_subido) -> Image.Image:
    """Lee y normaliza la imagen subida para que no falle por rotación o tamaño en móvil."""
    archivo_subido.seek(0)
    with Image.open(archivo_subido) as im:
        img_limpia = ImageOps.exif_transpose(im).convert("RGB")
        img_limpia.thumbnail((1200, 1200))
        return img_limpia.copy()


def preparar_imagen(img: Image.Image, tf_module) -> np.ndarray:
    img_rgb = img.convert("RGB").resize(IMG_SIZE)
    arr = tf_module.keras.utils.img_to_array(img_rgb)
    arr = tf_module.keras.applications.mobilenet_v2.preprocess_input(arr)
    return np.expand_dims(arr, axis=0)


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
        f'<div class="marco-patita"><img src="data:image/jpeg;base64,{patita_b64}" alt="Patitas cute"></div>',
        unsafe_allow_html=True,
    )

col_izq, col_der = st.columns([1.05, 1.25], gap="large")

with col_izq:
    st.markdown(
        f'<div class="ficha-rosa"><b>{PATITA_BLANCA_SVG} Subir fotografía de tu mascota</b></div>',
        unsafe_allow_html=True,
    )
    foto = st.file_uploader(
        "Elige una imagen (JPG, PNG o WEBP)",
        type=["jpg", "jpeg", "png", "webp"],
        label_visibility="collapsed",
    )

    imagen_lista = None
    if foto is not None:
        try:
            imagen_lista = cargar_imagen_segura(foto)
            vista_previa = imagen_lista.copy()
            vista_previa.thumbnail((640, 640))
            st.image(vista_previa, caption="Vista previa de la foto", use_container_width=True)
            analizar = st.button("Analizar imagen", type="primary", use_container_width=True)
        except Exception as e:
            analizar = False
            st.error(f"No se pudo cargar la imagen (prueba con otra o de menor peso): {e}")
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
    if imagen_lista is not None and analizar:
        estado_carga = st.empty()
        if cargando_b64:
            estado_carga.markdown(
                f'<div class="cargando-custom"><img src="data:image/jpeg;base64,{cargando_b64}" alt="Cargando"><span>Revisando la imagen...</span></div>',
                unsafe_allow_html=True,
            )
        try:
            modelo, tf_mod = obtener_modelo(RUTA_MODELO_POR_DEFECTO)
            lote = preparar_imagen(imagen_lista, tf_mod)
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
        except Exception as e:
            estado_carga.empty()
            st.error(f"Error al analizar la imagen: {e}")
    else:
        st.write("Sube una foto de tu perrito o gatito y pulsa **Analizar imagen** para ver los porcentajes.")

