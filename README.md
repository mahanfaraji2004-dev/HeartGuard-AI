
# ❤️ HeartGuard AI
### سامانه هوشمند پیش‌بینی آریتمی قلبی

HeartGuard AI یک پروژه آموزشی در حوزه هوش مصنوعی و یادگیری ماشین است که با استفاده از الگوریتم Extra Trees Classifier، داده‌های ورودی را تحلیل کرده و احتمال وجود آریتمی قلبی را پیش‌بینی می‌کند.

## 🎯 اهداف پروژه

- پیاده‌سازی یک مدل یادگیری ماشین برای پیش‌بینی آریتمی قلبی
- آموزش و ارزیابی مدل با استفاده از داده‌های موجود
- تبدیل مدل آموزش‌دیده به فرمت ONNX
- طراحی رابط کاربری تحت وب برای دریافت اطلاعات و نمایش نتایج
- اجرای پیش‌بینی در مرورگر بدون نیاز به سرور پایتون

## 🤖 مشخصات مدل هوش مصنوعی

| مشخصات | مقدار |
|---|---|
| الگوریتم | Extra Trees Classifier |
| تعداد درخت‌ها | 150 |
| اندازه مجموعه داده | 5000 نمونه |
| داده‌های آموزش | 4000 نمونه |
| داده‌های آزمون | 1000 نمونه |
| نسبت تقسیم داده | 80% آموزش / 20% آزمون |
| Random State | 24 |
| Class Weight | Balanced |
| تعداد ویژگی‌های ورودی | 6 |

## 📊 ویژگی‌های ورودی مدل

1. QT Interval
2. T Wave Inversion
3. LF/HF Ratio
4. P Wave Amplitude
5. Blood Pressure Diastolic
6. ST Elevation

## 📈 نتایج ارزیابی مدل

**Model Accuracy: 79.40%**

### Classification Report

| Metric | Class 0 | Class 1 |
|---|---:|---:|
| Precision | 0.81 | 0.77 |
| Recall | 0.86 | 0.69 |
| F1-Score | 0.83 | 0.73 |

### Confusion Matrix

|  | Predicted Negative | Predicted Positive |
|---|---:|---:|
| Actual Negative | TN = 517 | FP = 81 |
| Actual Positive | FN = 125 | TP = 277 |

## 🛠️ تکنولوژی‌های استفاده‌شده

- Python
- Pandas
- Scikit-learn
- NumPy
- Joblib
- ONNX
- ONNX Runtime Web
- HTML
- CSS
- JavaScript

## 📁 ساختار پروژه

```text
HeartGuard_AI/
│
├── index.html
├── heartguard_model.onnx
├── heartguard_model.pkl
├── train_model.py
├── convert_model.py
├── test_onnx.py
├── arrhythmia.xlsx
└── README.md
```

## 🚀 نحوه اجرای پروژه

### 1. نصب کتابخانه‌ها

```bash
pip install pandas openpyxl scikit-learn joblib skl2onnx onnx onnxruntime
```

### 2. آموزش مدل

```bash
python train_model.py
```

### 3. تبدیل مدل به ONNX

```bash
python convert_model.py
```

### 4. آزمایش مدل

```bash
python test_onnx.py
```

### 5. اجرای رابط وب

```bash
python -m http.server 8000
```

سپس آدرس زیر را در مرورگر باز کنید:

```text
http://localhost:8000
```

## 🔍 آزمایش مدل ONNX

مدل تبدیل‌شده با استفاده از 100 نمونه از مجموعه داده آزمایش شد.

- Total Samples: 100
- Matching Predictions: 100
- All Predictions Match: True

نتایج نشان دادند که پیش‌بینی مدل ONNX با مدل اصلی Scikit-learn مطابقت دارد.

## ⚠️ سلب مسئولیت

این پروژه صرفاً با اهداف آموزشی و دانشگاهی توسعه داده شده است. خروجی مدل اعتبارسنجی بالینی نشده و نباید برای تشخیص بیماری، تصمیم‌گیری پزشکی یا انتخاب روش درمان استفاده شود.

---

**HeartGuard AI | Artificial Intelligence & Machine Learning Project**
