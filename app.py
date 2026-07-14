from flask import Flask, render_template, request
import sqlite3
import time

app = Flask(__name__)

# =========================
# DATABASE SETUP
# =========================

def init_db():

    conn = sqlite3.connect("art.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS artworks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        prompt TEXT,
        style TEXT,
        image_url TEXT
    )
    """)

    conn.commit()
    conn.close()


# =========================
# LOGIN PAGE
# =========================

@app.route('/')
def login():
    return render_template('login.html')


# =========================
# DASHBOARD
# =========================

@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():

    image_url = None

    if request.method == 'POST':

        prompt = request.form.get('prompt')
        style = request.form.get('style')

        if prompt:

            # Style-based prompt enhancement
            if style == "Anime":
                final_prompt = (
                    f"anime artwork, manga style, "
                    f"vibrant colors, highly detailed, {prompt}"
                )

            elif style == "Realistic":
                final_prompt = (
                    f"photorealistic, ultra realistic, "
                    f"professional photography, 8k, {prompt}"
                )

            elif style == "Fantasy":
                final_prompt = (
                    f"fantasy world, magical atmosphere, "
                    f"epic fantasy art, {prompt}"
                )

            elif style == "Cartoon":
                final_prompt = (
                    f"cartoon illustration, disney style, "
                    f"colorful artwork, {prompt}"
                )

            elif style == "Cyberpunk":
                final_prompt = (
                    f"cyberpunk city, neon lights, "
                    f"futuristic sci-fi atmosphere, {prompt}"
                )

            else:
                final_prompt = prompt

            final_prompt = final_prompt.replace(" ", "%20")

            image_url = (
                f"https://image.pollinations.ai/prompt/"
                f"{final_prompt}?seed={int(time.time())}"
            )

            # Save to database
            conn = sqlite3.connect("art.db")

            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO artworks
                (prompt, style, image_url)
                VALUES (?, ?, ?)
                """,
                (prompt, style, image_url)
            )

            conn.commit()
            conn.close()

    return render_template(
        'dashboard.html',
        image_url=image_url
    )


# =========================
# GALLERY PAGE
# =========================

@app.route('/gallery')
def gallery():

    conn = sqlite3.connect("art.db")

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM artworks ORDER BY id DESC"
    )

    artworks = cursor.fetchall()

    conn.close()

    return render_template(
        'gallery.html',
        artworks=artworks
    )


# =========================
# START APP
# =========================

if __name__ == '__main__':

    init_db()

    app.run(debug=True)