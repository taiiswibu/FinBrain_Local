import chromadb
from chromadb.utils import embedding_functions
import pandas as pd  # <--- THÊM DÒNG NÀY ĐỂ HẾT LỖI 'pd'


class VectorStorage:
    def __init__(self, path="vector_db"):
        self.client = chromadb.PersistentClient(path=path)
        self.model = embedding_functions.DefaultEmbeddingFunction()
        self.collection = self.client.get_or_create_collection(
            name="stocks_v3",
            embedding_function=self.model
        )

    def add_data(self, df: pd.DataFrame):
        # Chốt chặn nếu dữ liệu trống để tránh lỗi ValueError
        if df is None or df.empty:
            return

            # Kiểm tra nếu đã có dữ liệu thì không nạp lại (tránh nạp lâu)
        if self.collection.count() > 0:
            return

        ids = df['ticker'].astype(str).tolist()
        documents = []
        for _, row in df.iterrows():
            # Tạo mô tả chi tiết để RAG tìm kiếm thông minh hơn
            desc = f"{row.get('name', 'Unknown')} ({row['ticker']}) operates in {row.get('sector', 'Finance')}."
            documents.append(desc)

        if ids and documents:
            self.collection.upsert(ids=ids, documents=documents)