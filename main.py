import mysql.connector
from rapidfuzz import fuzz

# Kết nối MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="chatbot_ai"
)

cursor = conn.cursor()

# Hàm chatbot
def chatbot(user_input):

    # Lấy dữ liệu từ MySQL
    cursor.execute("SELECT question, answer FROM knowledge")

    rows = cursor.fetchall()

    best_score = 0
    best_answer = "Xin lỗi, tôi chưa hiểu câu hỏi."

    # So sánh với từng câu trong database
    for question, answer in rows:

        score = fuzz.ratio(
            user_input.lower(),
            question.lower()
        )

        # Nếu câu giống hơn
        if score > best_score:
            best_score = score
            best_answer = answer

    # Nếu độ giống đủ cao
    if best_score > 50:
        return best_answer
    else:
        return "Tôi chưa có thông tin phù hợp."

# Chạy chatbot
while True:

    user = input("Bạn: ")

    # Thoát chương trình
    if user.lower() == "exit":
        break

    response = chatbot(user)

    print("Bot:", response)