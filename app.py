from flask import Flask, render_template, request, jsonify
import aiml
import os

# Konfigurasi folder template agar sesuai dengan struktur Anda
app = Flask(__name__, template_folder='template')

# Muat basis pengetahuan AIML dari lokasi yang pasti, bukan dari folder
# tempat perintah Python dijalankan.
BRAIN_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "brain.aiml")
kernel = None
brain_last_modified = None


def load_brain():
    """Muat ulang AIML jika brain.aiml baru saja diubah."""
    global kernel, brain_last_modified

    if not os.path.isfile(BRAIN_PATH):
        raise FileNotFoundError("File brain.aiml tidak ditemukan.")

    last_modified = os.path.getmtime(BRAIN_PATH)
    if kernel is None or brain_last_modified != last_modified:
        new_kernel = aiml.Kernel()
        new_kernel.learn(BRAIN_PATH)
        kernel = new_kernel
        brain_last_modified = last_modified
        print("Basis pengetahuan AIML berhasil dimuat.")


load_brain()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/history.html")
def history():
    return render_template("history.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_input = data.get("message", "").strip()

    if not user_input:
        return jsonify({"reply": "Silakan masukkan pertanyaan terlebih dahulu."}), 400

    # Perubahan pertanyaan/jawaban pada brain.aiml langsung digunakan
    # tanpa perlu menghentikan dan menjalankan ulang server.
    load_brain()
    response = kernel.respond(user_input)
    
    if not response:
        response = "maaf, saya belum dilatih kalau tanya yang itu 😅."
        
    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(debug=True)
