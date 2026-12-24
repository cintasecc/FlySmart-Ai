# ✈️ FlySmart AI
### Sistem Prediksi Kepuasan Penumpang Pesawat

FlySmart AI merupakan aplikasi berbasis Machine Learning yang dirancang untuk memprediksi tingkat kepuasan penumpang maskapai penerbangan berdasarkan informasi penumpang, detail penerbangan, dan penilaian layanan maskapai.

Aplikasi ini menggunakan dua algoritma klasifikasi, yaitu **Feedforward Neural Network (FNN)** dan **Random Forest**, yang hasil prediksinya dapat dibandingkan melalui antarmuka web interaktif berbasis Streamlit.

---

## 📌 Gambaran Umum Proyek

FlySmart AI memiliki dua fitur utama:

- **Prediksi Kepuasan Penumpang** — Memprediksi apakah penumpang merasa puas atau netral/tidak puas berdasarkan data yang dimasukkan.
- **Evaluasi Performa Model** — Menampilkan dan membandingkan performa model FNN dan Random Forest menggunakan metrik evaluasi klasifikasi.

## 🧠 Model Machine Learning

Proyek ini menggunakan dua algoritma *Supervised Learning* untuk klasifikasi.

| Model | Deskripsi |
|---|---|
| Feedforward Neural Network (FNN) | Model jaringan saraf dengan tiga lapisan tersembunyi yang terdiri dari 64, 32, dan 16 neuron. |
| Random Forest | Algoritma ensemble yang menggunakan 100 pohon keputusan untuk menghasilkan prediksi. |

Kedua model menggunakan tahapan preprocessing yang sama, meliputi normalisasi data numerik dan encoding data kategorikal.

## 📊 Dataset

Proyek ini menggunakan dataset kepuasan penumpang maskapai penerbangan yang dibagi menjadi dua bagian:

| Dataset | Jumlah Data |
|---|---:|
| Data Pelatihan (Training) | 103.904 |
| Data Pengujian (Testing) | 25.976 |
| **Total** | **129.880** |

Dataset mencakup informasi demografis penumpang, detail perjalanan, jarak penerbangan, penilaian layanan, serta keterlambatan penerbangan.

### Fitur Dataset

Beberapa atribut yang digunakan dalam proses prediksi meliputi:

- Gender
- Customer Type
- Age
- Type of Travel
- Class
- Flight Distance
- Departure Delay
- Arrival Delay
- Inflight WiFi Service
- Online Booking
- Seat Comfort
- Inflight Entertainment
- Food and Drink
- Baggage Handling
- Check-in Service
- Cleanliness
- Penilaian layanan maskapai lainnya.

**Variabel Target:**
- `satisfied` — Penumpang merasa puas.
- `neutral or dissatisfied` — Penumpang merasa netral atau tidak puas.

## 📈 Hasil Evaluasi Model

Berdasarkan hasil pengujian pada dataset testing, diperoleh hasil sebagai berikut:

| Metrik Evaluasi | FNN | Random Forest |
|---|---:|---:|
| Accuracy | 96,09% | 96,19% |
| Precision | 96,99% | 96,90% |
| Recall | 94,01% | 94,34% |
| F1-Score | 95,48% | 95,61% |

Random Forest memperoleh nilai Accuracy dan F1-Score sedikit lebih tinggi, sedangkan FNN memiliki nilai Precision sedikit lebih tinggi.

## 🖥️ Fitur Aplikasi

Aplikasi dikembangkan menggunakan Streamlit dengan dua fitur utama.

### 1. Prediksi Kepuasan Penumpang

Pengguna dapat memasukkan informasi penumpang, detail penerbangan, dan penilaian layanan untuk mendapatkan hasil prediksi menggunakan kedua model yang telah dilatih.

### 2. Evaluasi Model

Pengguna dapat melihat metrik evaluasi serta membandingkan performa model Feedforward Neural Network dan Random Forest.

## 🛠️ Teknologi yang Digunakan

- **Python 3.12** — Bahasa pemrograman utama.
- **Streamlit** — Pengembangan antarmuka aplikasi web.
- **Pandas & NumPy** — Pengolahan dan manipulasi data.
- **Scikit-learn** — Implementasi algoritma Machine Learning dan preprocessing.
- **Joblib** — Penyimpanan dan pemuatan model.
- **Matplotlib & Seaborn** — Visualisasi data.
- **Jupyter Notebook** — Pengembangan dan pelatihan model.

## 📂 Struktur Proyek

```text
FlySmart-AI/
│
├── app.py
│
├── dataset/
│   ├── train.csv
│   └── test.csv
│
├── models/
│   ├── fnn.joblib
│   ├── random_forest.joblib
│   ├── preprocessor.joblib
│   ├── metadata.joblib
│   └── results.csv
│
├── training.ipynb
├── requirements.txt
└── README.md
```

## ⚙️ Instalasi dan Menjalankan Aplikasi

### 1. Clone Repository

```bash
git clone https://github.com/cintasecc/FlySmart-Ai.git
cd FlySmart-AI
```

### 2. Membuat Virtual Environment

```bash
python3.12 -m venv .venv
```

Aktifkan virtual environment:

**macOS / Linux**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 3. Instalasi Library

```bash
pip install -r requirements.txt
```

### 4. Menjalankan Aplikasi

```bash
streamlit run app.py
```

Aplikasi dapat diakses melalui browser pada alamat:

```text
http://localhost:8501
```

## 🚀 Deployment

Aplikasi FlySmart AI dapat di-deploy menggunakan [Streamlit Community Cloud](https://share.streamlit.io/).

Konfigurasi deployment:

- Repository: `cintasecc/FlySmart-Ai`
- Branch: `main`
- Main file: `app.py`
- Versi Python: `3.12`

## 📓 Proses Pelatihan Model

Proses pengembangan dan pelatihan model dilakukan melalui file `training.ipynb`, dengan tahapan:

1. Memuat dataset dan melakukan eksplorasi data (EDA).
2. Melakukan pembersihan data.
3. Memisahkan fitur dan variabel target.
4. Melakukan preprocessing data numerik dan kategorikal.
5. Melatih model Feedforward Neural Network.
6. Melatih model Random Forest.
7. Mengevaluasi dan membandingkan performa kedua model.
8. Menyimpan model terlatih dan komponen preprocessing.

Model yang telah dilatih disimpan dalam folder `models/` dan digunakan secara langsung oleh aplikasi Streamlit.

---

## 👩‍💻 Pengembang

**Sasmitha Auliyah Ramadhani**

GitHub: [@cintasecc](https://github.com/cintasecc)

---

*FlySmart AI — Mengolah Data, Memahami Kepuasan Penumpang.*