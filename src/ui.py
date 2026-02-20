import streamlit as st
from src.etl import DataPipeline
from src.llm_engine import FinancialAnalystAI
from src.vector_db import VectorStorage
import pandas as pd
import time


def render_ui():
    # 1. Cấu hình tiêu chuẩn 2026
    st.set_page_config(page_title="FinBrain AI | Pro Terminal", page_icon="📈", layout="wide")

    # 2. Hệ thống CSS Custom: Tập trung vào độ rõ nét và tính chuyên nghiệp
    st.markdown("""
        <style>
        /* Nền tối sâu giúp nổi bật dữ liệu */
        .stApp { background-color: #0f172a; color: #f1f5f9; }

        /* Sidebar Navy đậm */
        section[data-testid="stSidebar"] { background-color: #1e293b !important; border-right: 1px solid #334155; }

        /* Metric Cards phong cách Glassmorphism */
        [data-testid="stMetric"] {
            background-color: #1e293b;
            border: 1px solid #334155;
            border-radius: 12px;
            padding: 15px;
            box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1);
        }
        [data-testid="stMetricLabel"] { color: #94a3b8 !important; font-size: 0.9rem !important; }
        [data-testid="stMetricValue"] { color: #38bdf8 !important; font-size: 1.8rem !important; font-weight: 700 !important; }

        /* Khung gợi ý câu hỏi */
        .suggestion-box {
            background-color: #334155;
            padding: 10px;
            border-radius: 8px;
            margin-bottom: 5px;
            border-left: 4px solid #38bdf8;
            font-size: 0.9rem;
        }

        /* Tùy chỉnh chat bubble */
        .stChatMessage { background-color: #1e293b !important; border-radius: 10px; border: 1px solid #334155; }
        </style>
    """, unsafe_allow_html=True)

    # 3. Sidebar điều hướng và Gợi ý
    with st.sidebar:
        st.title("🛡️ FinBrain Pro")
        st.caption("AI Research Terminal | v3.0")
        st.markdown("---")

        st.subheader("💡 English Prompts (Recommended)")
        st.markdown("""
        <div class='suggestion-box'><b>Basic:</b> Show top 5 companies by market cap</div>
        <div class='suggestion-box'><b>Analytics:</b> Plot a bar chart of average market cap per sector</div>
        <div class='suggestion-box'><b>RAG Search:</b> Find companies in renewable energy and list their tickers</div>
        <div class='suggestion-box'><b>Deep Dive:</b> Compare the market cap of tech companies vs energy companies</div>
        """, unsafe_allow_html=True)

        st.markdown("---")
        if st.button("🔄 Reload Database", key="reload", type="primary"):
            DataPipeline().fetch_data(force_update=True)
            st.rerun()

    # 4. Dashboard Main Section
    st.title("Financial Analysis Dashboard")

    df = DataPipeline().fetch_data()

    if df is not None:
        # Hàng Metrics
        c1, c2, c3 = st.columns(3)
        c1.metric("Universe Size", f"{len(df):,}")
        c2.metric("Engine Status", "RAG Optimized")
        c3.metric("LLM Model", "Qwen 2.5 Coder")

        # Khởi tạo Vector DB với Persistent Check
        if 'vdb_ready' not in st.session_state:
            with st.status("🧠 Initializing AI Brain...", expanded=False) as status:
                v_db = VectorStorage()
                v_db.add_data(df)
                st.session_state.vdb_ready = True
                status.update(label="✅ Brain Ready!", state="complete")

        st.divider()

        # 5. Phân vùng Chat và Kết quả
        if "messages" not in st.session_state:
            st.session_state.messages = []

        # Hiển thị lịch sử chat
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        # Input điều khiển
        if prompt := st.chat_input("Enter your analysis request..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"): st.markdown(prompt)

            with st.chat_message("assistant"):
                with st.spinner("🤖 Processing data..."):
                    # Gọi LLM với Instruction ép code tiếng Anh
                    response = FinancialAnalystAI().analyze(df, prompt)
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
    else:
        st.error("Data connection failed. Please check your source CSV.")