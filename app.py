from flask import Flask, render_template, send_file
import qrcode
import io
import os

app = Flask(__name__)

PROFILE = {
    "name": "أ. منجد جبار",
    "title": "مدرس كيمياء خصوصي",
    "subject": "الكيمياء • المرحلة الثانوية",
    "links": [
        {
            "platform": "telegram",
            "label": "تيليجرام",
            "url": "https://t.me/munjedh",
            "color": "#0088cc",
            "svg": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 0C5.373 0 0 5.373 0 12s5.373 12 12 12 12-5.373 12-12S18.627 0 12 0zm5.562 8.248-1.97 9.289c-.145.658-.537.818-1.084.508l-3-2.21-1.447 1.394c-.16.16-.295.295-.605.295l.213-3.053 5.56-5.023c.242-.213-.054-.333-.373-.12L7.088 14.41l-2.95-.924c-.64-.203-.654-.64.136-.953l11.527-4.448c.537-.194 1.006.131.761.163z"/></svg>'
        },
        {
            "platform": "tiktok",
            "label": "تيك توك",
            "url": "https://www.tiktok.com/@munjedjabbar",
            "color": "#ff0050",
            "svg": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M19.59 6.69a4.83 4.83 0 01-3.77-4.25V2h-3.45v13.67a2.89 2.89 0 01-2.88 2.5 2.89 2.89 0 01-2.89-2.89 2.89 2.89 0 012.89-2.89c.28 0 .54.04.79.1V9.01a6.32 6.32 0 00-.79-.05 6.34 6.34 0 00-6.34 6.34 6.34 6.34 0 006.34 6.34 6.34 6.34 0 006.33-6.34V8.69a8.18 8.18 0 004.78 1.52V6.74a4.85 4.85 0 01-1.01-.05z"/></svg>'
        },
        {
            "platform": "youtube",
            "label": "يوتيوب",
            "url": "https://youtube.com/@msc.munjedjabbar5744",
            "color": "#ff0000",
            "svg": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M23.498 6.186a3.016 3.016 0 00-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 00.502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 002.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 002.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg>'
        },
        {
            "platform": "facebook",
            "label": "فيس بوك",
            "url": "https://www.facebook.com/share/1CALPpkrSB/",
            "color": "#1877f2",
            "svg": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg>'
        },
    ]
}

PAGE_URL = "http://localhost:5000"  # غيّر هذا بعد الرفع على السيرفر

@app.route("/")
def index():
    return render_template("index.html", profile=PROFILE, page_url=PAGE_URL)

@app.route("/qr")
def qr_code():
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=2,
    )
    qr.add_data(PAGE_URL)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#7c3aed", back_color="#0d0d1a")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return send_file(buf, mimetype="image/png")

if __name__ == "__main__":
    app.run(debug=True)
