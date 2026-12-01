# 📱 Mobile Price Analytics Web App

Web app phân tích và dự đoán giá điện thoại với giao diện đẹp, đầy đủ 9 trang, **gộp tất cả vào 1 file `app.py` duy nhất**.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-ff4b4b?logo=streamlit)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange)

## 🌐 Live Demo

[![Live Demo](https://img.shields.io/badge/Live_Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://smartphone-price-prediction-ml.streamlit.app/)

👉 [Trải nghiệm ứng dụng trực tuyến](https://smartphone-price-prediction-ml.streamlit.app/)

## ✨ Tính năng

- 🏠 **Dashboard** – KPI cards, biểu đồ tổng quan, insights nhanh
- 📊 **Khám phá Dữ liệu** – Filter đa chiều, tải CSV, thống kê
- 📈 **Phân tích & Insight** – EDA 5 góc nhìn chuyên sâu
- 🎨 **Biểu đồ Trực quan** – 9 loại chart tương tác (Bar, Scatter, Heatmap, Histogram, Box, Bubble, 3D, Radar, Sunburst)
- 🔮 **Dự đoán Giá** – Form nhập cấu hình hoặc chọn preset, kết quả có khoảng tin cậy
- ⚖️ **So sánh điện thoại** – So sánh cấu hình hai dòng điện thoại và biểu đồ radar
- 🎯 **Gợi ý điện thoại** – Gợi ý theo ngân sách, RAM và nhu cầu sử dụng
- 🤖 **Hiệu năng Mô hình** – So sánh 5 thuật toán (MAE, RMSE, R²)
- ℹ️ **Giới thiệu** – Tài liệu & hướng dẫn sử dụng

## 📂 Cấu trúc project

```
mobile_price_analysis/
│
├── app.py                          # ⭐ TOÀN BỘ UI 9 TRANG ở 1 file (chạy streamlit run app.py)
├── main.py                         # CLI: chạy toàn bộ pipeline
├── requirements.txt                # Dependencies
├── README.md
│
├── src/                            # 🔧 Backend (giữ nguyên)
│   ├── __init__.py
│   ├── data_generator.py           # Sinh dữ liệu mẫu
│   ├── data_cleaning.py            # Làm sạch dữ liệu
│   ├── eda_analysis.py             # Phân tích EDA (CLI)
│   ├── visualization.py            # Biểu đồ Matplotlib (CLI)
│   ├── model_training.py           # Huấn luyện ML
│   └── ui_utils.py                 # Helpers UI cho Streamlit
│
├── .streamlit/
│   └── config.toml                 # Theme Streamlit
│
├── static/
│   └── style.css                   # Custom CSS
│
├── data/                           # Dữ liệu (tự tạo)
└── outputs/                        # Kết quả ML (tự tạo)
    ├── figures/
    ├── models/
    └── reports/
```

## 🚀 Cài đặt & Chạy

### Bước 1: Cài thư viện

```bash
pip install -r requirements.txt
```

### Bước 2: Chuẩn bị dữ liệu & train model (chỉ cần 1 lần)

```bash
python main.py
```

Hoặc sử dụng file CSV của bạn:

```bash
python main.py --input-file path/to/your/mobile_data.csv
```

Project hiện đã hỗ trợ tự động đổi tên một số cột phổ biến từ dataset Kaggle như:
`Company` → `brand`, `Name` → `model`, `RAM` → `ram_gb`,
`External_Memory` → `storage_gb`, `Battery` → `battery_mah`,
`Camera` → `camera_mp`, `Display` → `screen_inch`, `Price` → `price_million_vnd`.

Lệnh này sẽ:
- ✅ Sinh 1500 dòng dữ liệu mẫu (nếu không có file input)
- ✅ Làm sạch dữ liệu
- ✅ Huấn luyện 5 mô hình và lưu mô hình tốt nhất

### Bước 3: Khởi động web app

```bash
python -m streamlit run app.py
```

Web app tự động mở tại `http://localhost:8501`. Dùng **sidebar bên trái** để chuyển giữa các trang.

## 🎨 Thiết kế

- **Single-file architecture** – Toàn bộ 9 trang trong `app.py` duy nhất, dễ đọc, dễ sửa
- **Sidebar navigation** – Chuyển trang bằng radio button trong sidebar
- **Backend tách biệt** – Logic xử lý data/ML ở `src/`, UI ở `app.py`
- **Custom theme** – Gradient tím-hồng hiện đại, font Inter
- **Plotly charts** – Tương tác mượt, zoom/pan/hover
- **Responsive** – Hoạt động tốt trên mọi kích thước màn hình

## 🤖 Mô hình Machine Learning

| Mô hình | Loại |
|---------|------|
| Linear Regression | Tuyến tính |
| Ridge Regression | Tuyến tính + L2 |
| Decision Tree | Cây |
| Random Forest | Ensemble (Bagging) |
| Gradient Boosting | Ensemble (Boosting) |

**Chỉ số đánh giá:** MAE, RMSE, R² + Cross-validation 5-fold

## 🔧 Tùy chỉnh

### Dùng dữ liệu thật của bạn

Chuẩn bị file CSV của bạn với các cột:

| Cột | Kiểu | Mô tả |
|-----|------|-------|
| `brand` | string | Hãng |
| `model` | string | Tên model |
| `ram_gb` | float | RAM (GB) |
| `storage_gb` | float | Bộ nhớ (GB) |
| `battery_mah` | float | Pin (mAh) |
| `camera_mp` | float | Camera (MP) |
| `screen_inch` | float | Màn hình (inch) |
| `cpu_cores` | int | Số nhân CPU |
| `price_million_vnd` | float | Giá (triệu VNĐ) |

Sau đó chạy pipeline với file của bạn:
```bash
python main.py --input-file path/to/your/mobile_data.csv
```

Hoặc thay thế file mặc định và chạy:
```bash
cp path/to/your/mobile_data.csv data/mobile_phones.csv
python main.py
```

Rồi restart web app.

### Đổi theme

Sửa `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#6366f1"
backgroundColor = "#ffffff"
```

### Thêm trang mới

Mở `app.py`, thêm option mới vào radio navigation rồi thêm nhánh `elif PAGE == "... Tên trang mới":` tương ứng.

## 🧪 Chạy từng module riêng (CLI)

```bash
python -m src.data_generator      # Sinh dữ liệu
python -m src.data_cleaning       # Làm sạch
python -m src.eda_analysis        # EDA trong terminal
python -m src.visualization       # Vẽ matplotlib PNG
python -m src.model_training      # Train 5 models
```


## 📸 Giao diện thực tế

![Dashboard Mobile Price Analytics](docs/images/dashboard.png)

Dashboard hiển thị 1.422 mẫu điện thoại, 10 thương hiệu, giá trung bình 25,7 triệu VNĐ và khoảng giá 10,3–59,7 triệu VNĐ.

Giao diện hiện tại có thêm chức năng so sánh và gợi ý điện thoại; tổng cộng 9 mục điều hướng.

## 📊 Kết quả đánh giá mô hình

| Mô hình | MAE | RMSE | R² | CV R² (mean) | CV R² (std) |
|---|---:|---:|---:|---:|---:|
| Linear Regression | 2.5709 | 3.4423 | 0.8924 | 0.8687 | 0.0192 |
| Ridge Regression | 2.5714 | 3.4470 | 0.8921 | 0.8686 | 0.0190 |
| Gradient Boosting | 2.6927 | 3.5787 | 0.8837 | 0.8417 | 0.0101 |
| Random Forest | 2.7857 | 3.7255 | 0.8739 | 0.8476 | 0.0129 |
| Decision Tree | 3.3647 | 4.4971 | 0.8163 | 0.7653 | 0.0281 |

Linear Regression đạt R² cao nhất (0,8924) và MAE, RMSE thấp nhất trong bảng kết quả. R² thể hiện tỷ lệ phương sai được giải thích trên tập đánh giá, không phải độ chính xác phân loại. MAE và RMSE tính theo triệu VNĐ.

[Báo cáo kết quả chi tiết](outputs/reports/model_comparison.csv)

## 👨‍💻 Tác giả

**Bùi Tấn Sang** — Dự án cá nhân.

[GitHub](https://github.com/tbsang01234-crypto)
