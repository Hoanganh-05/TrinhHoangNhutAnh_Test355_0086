from flask import Flask, request, jsonify
from cipher.ecc import ECCCipher

app = Flask(__name__)
ecc_cipher = ECCCipher()


@app.route("/api/ecc/generate_keys", methods=["GET"])
def ecc_generate_keys():
    ecc_cipher.generate_keys()
    return jsonify({"message": "Keys generated successfully"})


@app.route("/api/ecc/sign", methods=["POST"])
def ecc_sign():
    data = request.get_json()
    message = data["message"]

    sk, vk = ecc_cipher.load_keys()
    signature = ecc_cipher.sign(message, sk)   # tra ve bytes

    # bytes -> chuoi hex de gui qua JSON
    return jsonify({"signature": signature.hex()})


@app.route("/api/ecc/verify", methods=["POST"])
def ecc_verify():
    data = request.get_json()
    message = data["message"]
    signature_hex = data["signature"]

    sk, vk = ecc_cipher.load_keys()
    signature = bytes.fromhex(signature_hex)   # chuoi hex -> bytes
    is_verified = ecc_cipher.verify(message, signature, vk)

    return jsonify({"is_verified": is_verified})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
