import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib

# ==========================
# TẠO DỮ LIỆU HUẤN LUYỆN MẪU
# ==========================
data = pd.DataFrame({
    "gio": [1,2,3,4,5,6,7,8,9,10],
    "so_app": [1,2,2,3,4,5,6,7,8,9],
    "muc_do": [
        "Bình thường",
        "Bình thường",
        "Nguy cơ",
        "Nguy cơ",
        "Nguy cơ",
        "Cảnh báo cao",
        "Cảnh báo cao",
        "Cảnh báo cao",
        "Cảnh báo cao",
        "Cảnh báo cao"
    ]
})

X = data[["gio", "so_app"]]
y = data["muc_do"]

model = DecisionTreeClassifier()
model.fit(X, y)

# ==========================
# LƯU MÔ HÌNH
# ==========================
joblib.dump(model, "model.pkl")

print("✅ Đã train và lưu model.pkl thành công!")
