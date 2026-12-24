import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="FlySmart AI",
    page_icon="✈️",
    layout="wide"
)

# Memuat model
MODEL_DIR = Path(__file__).parent / "models"

@st.cache_resource
def load_models():
    fnn = joblib.load(MODEL_DIR / "fnn.joblib")
    rf = joblib.load(MODEL_DIR / "random_forest.joblib")
    preprocessor = joblib.load(MODEL_DIR / "preprocessor.joblib")
    metadata = joblib.load(MODEL_DIR / "metadata.joblib")

    return fnn, rf, preprocessor, metadata

model_fnn, model_rf, preprocessor, metadata = load_models()

st.title("✈️ FlySmart AI")
st.caption("Airline Passenger Satisfaction Prediction")

# Navigasi
tab1, tab2 = st.tabs([
    "Prediksi Kepuasan",
    "Evaluasi Model"
])

with tab1:

    st.header("Data Penumpang")

    with st.form("prediction_form"):

        col1, col2 = st.columns(2)

        with col1:
            gender = st.selectbox(
                "Jenis Kelamin", ["Male", "Female"]
            )

            age = st.number_input(
                "Usia", min_value=7, max_value=100, value=25
            )

            customer = st.selectbox(
                "Tipe Pelanggan",
                ["Loyal Customer", "disloyal Customer"]
            )

            travel = st.selectbox(
                "Tujuan Perjalanan",
                ["Business travel", "Personal Travel"]
            )

        with col2:
            flight_class = st.selectbox(
                "Kelas Penerbangan",
                ["Business", "Eco", "Eco Plus"]
            )

            distance = st.number_input(
                "Jarak Penerbangan", min_value=1, value=850
            )

            departure = st.number_input(
                "Keterlambatan Keberangkatan (Menit)",
                min_value=0,
                value=0
            )

            arrival = st.number_input(
                "Keterlambatan Kedatangan (Menit)",
                min_value=0,
                value=0
            )

        st.subheader("Penilaian Pelayanan")
        st.caption("Masukkan skor pelayanan sesuai skala dataset 0–5.")

        services = {
            "Inflight wifi service": "Layanan WiFi",
            "Departure/Arrival time convenient": "Kenyamanan Jadwal",
            "Ease of Online booking": "Kemudahan Pemesanan",
            "Gate location": "Lokasi Gate",
            "Food and drink": "Makanan dan Minuman",
            "Online boarding": "Online Boarding",
            "Seat comfort": "Kenyamanan Kursi",
            "Inflight entertainment": "Hiburan",
            "On-board service": "Pelayanan di Pesawat",
            "Leg room service": "Ruang Kaki",
            "Baggage handling": "Penanganan Bagasi",
            "Checkin service": "Check-in",
            "Inflight service": "Layanan Penerbangan",
            "Cleanliness": "Kebersihan"
        }

        ratings = {}
        columns = st.columns(2)

        for i, (feature, label) in enumerate(services.items()):
            with columns[i % 2]:
                ratings[feature] = st.slider(
                    label, 0, 5, 3
                )

        submitted = st.form_submit_button(
            "Prediksi Kepuasan Penumpang",
            type="primary"
        )

    if submitted:

        data = {
            "Gender": gender,
            "Customer Type": customer,
            "Age": age,
            "Type of Travel": travel,
            "Class": flight_class,
            "Flight Distance": distance,
            "Departure Delay in Minutes": departure,
            "Arrival Delay in Minutes": arrival
        }

        data.update(ratings)

        input_data = pd.DataFrame(
            [data],
            columns=metadata["feature_columns"]
        )

        processed = preprocessor.transform(input_data)

        st.subheader("Hasil Prediksi")

        models = {
            "Feedforward Neural Network": model_fnn,
            "Random Forest": model_rf
        }

        result_columns = st.columns(2)

        for column, (name, model) in zip(
            result_columns, models.items()
        ):

            prediction = model.predict(processed)[0]
            probability = model.predict_proba(processed)[0]
            confidence = max(probability) * 100

            with column:
                st.markdown(f"### {name}")

                if prediction == 1:
                    st.success("Penumpang Puas")
                else:
                    st.warning("Penumpang Netral atau Tidak Puas")

                st.metric(
                    "Probabilitas Prediksi",
                    f"{confidence:.2f}%"
                )

        st.caption(
            "Probabilitas merupakan estimasi model, "
            "bukan jaminan kepuasan penumpang."
        )

with tab2:

    st.header("Perbandingan Kinerja Model")

    results = pd.read_csv(MODEL_DIR / "results.csv")

    st.dataframe(results.round(4), hide_index=True)

    st.bar_chart(results.set_index("Model"))

    st.info(
        "Kedua model dievaluasi menggunakan "
        "25.976 data testing."
    )