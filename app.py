from flask import Flask, render_template, request, redirect, session
from openai import OpenAI
import mysql.connector

app = Flask(__name__)

app.secret_key = "123456"

# =========================
# OPENROUTER AI
# =========================

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
)

# =========================
# MYSQL
# =========================

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="chatbot_ai"
)

cursor = conn.cursor(dictionary=True)

# =========================
# LOGIN
# =========================

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        phone = request.form["phone"]

        session["phone"] = phone

        # Kiểm tra user tồn tại chưa
        cursor.execute(
            "SELECT * FROM users WHERE phone=%s",
            (phone,)
        )

        user = cursor.fetchone()

        # Nếu chưa có -> tạo user
        if not user:

            cursor.execute(
                "INSERT INTO users(phone) VALUES(%s)",
                (phone,)
            )

            conn.commit()

        return redirect("/chat")

    return render_template("login.html")

# =========================
# CHAT
# =========================

@app.route("/chat", methods=["GET", "POST"])
def chat():

    if "phone" not in session:
        return redirect("/")

    phone = session["phone"]

    # Nếu user gửi tin nhắn
    if request.method == "POST":

        user_message = request.form["message"]

        # =========================
        # LƯU TIN NHẮN USER
        # =========================

        cursor.execute(
            """
            INSERT INTO chat_history(phone, sender, message)
            VALUES(%s, %s, %s)
            """,
            (phone, "user", user_message)
        )

        conn.commit()

        # =========================
        # GỬI TỚI AI
        # =========================

        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": """
                    Bạn là AI chatbot chuyên tư vấn xe máy Honda tại Việt Nam.
                    Trả lời tự nhiên như con người.
                    """
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ]
        )

        ai_response = response.choices[0].message.content

        # =========================
        # LƯU TIN NHẮN AI
        # =========================

        cursor.execute(
            """
            INSERT INTO chat_history(phone, sender, message)
            VALUES(%s, %s, %s)
            """,
            (phone, "ai", ai_response)
        )

        conn.commit()

    # =========================
    # LOAD TOÀN BỘ CHAT CŨ
    # =========================

    cursor.execute(
        """
        SELECT * FROM chat_history
        WHERE phone=%s
        ORDER BY id ASC
        """,
        (phone,)
    )

    messages = cursor.fetchall()

    return render_template(
        "chat.html",
        messages=messages
    )

# =========================
# LOGOUT
# =========================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")

# =========================

if __name__ == "__main__":
    app.run(debug=True)