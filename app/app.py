import sys
from pathlib import Path
import streamlit as st
import time

# Позволяет запускать `streamlit run app/app.py` из корня проекта
# и при этом импортировать inference/ и utils/ как пакеты верхнего уровня.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


from auth import user_login, user_logout
from backend.model import load_model, predict_image
from backend.processing import convert_image_for_yolo, convert_image_to_png
import backend.logging_config


def clear_result():
    st.session_state.result_image = None


if st.session_state.get("authenticated", False):
    @st.cache_resource
    def load_yolo():
        return load_model()


    if "result_image" not in st.session_state:
        st.session_state.result_image = None

    with st.container(border=True):
        header_col, logout_col = st.columns([5, 1], vertical_alignment="top")
        with header_col:
            st.title("Анализ строительных конструкций", wrap=True)
        with logout_col:
            if st.button("выход", icon=":material/logout:", use_container_width=True):
                user_logout()
                st.rerun()
        st.write("Загрузите фотографии для обнаружения дефектов")

        with st.container(width="stretch"):
            col_left, col_right = st.columns(2)

            with col_left:
                uploaded_file = st.file_uploader(
                    "Загрузите фото",
                    type=["jpg", "jpeg", "png"],
                    key="uploaded_image",
                    on_change=clear_result
                )

                if uploaded_file:
                    st.image(uploaded_file, caption="Исходное изображние")

                start_button = st.button("Начать обработку", type="primary", icon=":material/play_arrow:")

            if start_button:
                progress_bar = st.progress(0, text="Начинаем анализ...")
                time.sleep(0.2)
                if uploaded_file is not None:
                    progress_bar.progress(10, text="Загрузка модели...")
                    time.sleep(0.2)
                    model = load_yolo()
                    progress_bar.progress(30, text="Подготовка изображения...")
                    time.sleep(0.2)
                    converted_image = convert_image_for_yolo(uploaded_file)
                    progress_bar.progress(50, text="Поиск дефектов...")
                    time.sleep(0.2)
                    result_predictions = predict_image(model, converted_image)
                    st.session_state.result_image = result_predictions[0].plot()
                    progress_bar.progress(100, text="Обработка завершена")

                else:
                    st.warning("Сначала загрузите фото")

            with col_right:
                if st.session_state.result_image is not None:
                    st.markdown('<div style="height: 96px;"></div>', unsafe_allow_html=True)
                    st.write("Результат анализа")
                    result_image_array = st.session_state.result_image
                    st.image(result_image_array, caption="Результат обработки")
                    result_image = convert_image_to_png(result_image_array)
                    st.download_button("Скачать результат", data=result_image, file_name="result.png", mime="image/png")
else:
    user_login()
