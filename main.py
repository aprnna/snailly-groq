from flask import Flask, request,  jsonify
from groq import Groq
import re
import json
from dotenv import dotenv_values

app = Flask(__name__)
env = dotenv_values(".env")
BASE_URL = env["BASE_URL"] or "http://localhost"
PORT = env["PORT"] or 5000
DEBUG = env["DEBUG"] or True
GROQ = env["GROQ_API_KEY"]


@app.route('/api/chat', methods=['POST'])
def predict():
    print("INI MASUK SINI!!!!!!!!!!!!!")
    try:
        data = request.json
        image_url = data.get('image_url')

        print("Ini IMAGE URL nya: ", image_url)
        client = Groq(
                api_key= GROQ,  # Fix os.environ usage
            )
        completion = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "Is this image related to porn or adult content? If it is porn or adult content, answer with 'porn' only; if it is not porn, answer with 'np'"
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": image_url
                            }
                        }
                    ]
                }
            ],
            temperature=0.1,
            max_tokens=3,
            top_p=1,
            stream=False,
            stop=None,
        )

        # Mengubah teks menjadi lowercase
        text = completion.choices[0].message.content.lower()
        # Menghapus tanda baca menggunakan regex
        text = re.sub(r'[^\w\s]', '', text)
        return jsonify({"hasil": text})
    except Exception as e:
        print("INI ERROR : ",e)
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run( host=BASE_URL, port=PORT, debug=DEBUG)
