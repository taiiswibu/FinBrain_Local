

---
# FinBrain Pro — Local AI Financial Research Terminal

> Privacy-First Financial Intelligence Platform powered by Local LLM + RAG Architecture

**FinBrain Pro** là hệ thống phân tích tài chính chạy hoàn toàn cục bộ, kết hợp **Generative AI**, **Vector Retrieval**, và **Structured Financial Data** nhằm cung cấp phân tích thị trường chứng khoán chính xác, bảo mật và có khả năng mở rộng production.

---

## 🚀 Key Features

* **Local LLM Engine**
  Chạy mô hình `Qwen2.5-Coder 1.5B` thông qua Ollama → không phụ thuộc cloud API, đảm bảo bảo mật dữ liệu.

* **RAG Pipeline (Retrieval-Augmented Generation)**
  Tích hợp **ChromaDB** để truy vấn ngữ nghĩa trên tập dữ liệu hàng trăm nghìn mã tài chính.

* **Natural Language → Data Analysis**
  Sử dụng **PandasAI** để chuyển câu hỏi tự nhiên thành truy vấn dữ liệu + visualization.

* **Modular System Architecture**
  Tách lớp rõ ràng: ETL — Retrieval — AI Engine — Interface.


---

## 🧠 System Architecture

```
User Query
    ↓
LLM Intent Parser
    ↓
Retriever (Vector DB)
    ↓
Structured Query Engine
    ↓
Context Builder
    ↓
Local LLM Reasoning
    ↓
Response + Insight
```

---

## 🛠 Tech Stack

| Layer            | Technology         |
| ---------------- | ------------------ |
| Language         | Python 3.12+       |
| Interface        | Streamlit          |
| LLM Runtime      | Ollama             |
| Model            | Qwen2.5-Coder 1.5B |
| Vector DB        | ChromaDB           |
| AI Orchestration | PandasAI           |
| Data Source      | FinanceDatabase    |

---

## 📦 Project Structure

```
FinBrain-Pro/
│
├── data/                # Cached financial datasets (gitignored)
├── vector_db/           # Embedded vectors (gitignored)
│
├── src/
│   ├── __init__.py
│   ├── etl.py           # Data ingestion + cleaning
│   ├── vector_db.py     # Embedding + storage logic
│   ├── llm_engine.py    # Prompt + reasoning engine
│   └── ui.py            # Streamlit interface
│
├── run.py               # Application entrypoint
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation Guide

### 1️⃣ Install Ollama

Download from

```
https://ollama.com/
```

Pull model:

```
ollama run qwen2.5-coder:1.5b
```

---

### 2️⃣ Setup Project

```
git clone https://github.com/yourusername/FinBrain-Pro.git
cd FinBrain-Pro

python -m venv venv
```

Activate environment:

**Windows**

```
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

### 3️⃣ Run Application

```
streamlit run run.py
```

---

## 💬 Example Queries

```
Show top 5 companies by market_cap
```

```
Plot revenue growth comparison of top 10 tickers
```

```
Find renewable energy companies with low volatility
```



### Core Methodology: Why RAG & Local AI?

Dự án này không chỉ sử dụng LLM đơn thuần mà kết hợp các kỹ thuật tiên tiến để tối ưu hóa việc phân tích dữ liệu tài chính:

* **RAG (Retrieval-Augmented Generation)**: Khắc phục giới hạn về "điểm dừng kiến thức" của AI bằng cách kết nối mô hình với dữ liệu thực tế từ `finance_data.csv`. Kỹ thuật này giúp loại bỏ tình trạng "ảo giác" (hallucination), ép AI trả lời dựa trên các con số thực tế thay vì suy đoán.
* **Vector Database (ChromaDB)**: Cho phép thực hiện **Semantic Search** (tìm kiếm ngữ nghĩa). Thay vì chỉ tìm đúng từ khóa, hệ thống có thể hiểu được bối cảnh (ví dụ: tìm "Clean Energy" sẽ trả về các công ty về gió, mặt trời) nhờ vào việc tính toán độ tương đồng vector.
* **Local LLM (Ollama & Qwen)**: Đảm bảo **quyền riêng tư tuyệt đối** cho dữ liệu tài chính vì mọi quy trình xử lý đều diễn ra trên máy cục bộ. Đồng thời, việc chạy mô hình 1.5B giúp tiết kiệm chi phí API và tối ưu hóa hiệu suất cho các máy cấu hình tầm trung.
* **PandasAI Integration**: Đóng vai trò là "thông dịch viên" biến câu hỏi tự nhiên thành các đoạn code Python thao tác dữ liệu chuẩn xác. Điều này cho phép người dùng thực hiện các thống kê phức tạp mà không cần kiến thức lập trình chuyên sâu.

---

