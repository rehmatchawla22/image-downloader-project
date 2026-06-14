from flask import Flask, render_template, request, send_from_directory, url_for
from download import download_images
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    images = []
    if request.method == 'POST':
        query = request.form['query'].strip()
        num_images = int(request.form['num_images'])
        folder_path = download_images(query, num_images)

        # List all image files in the folder
        images = [
            url_for('static', filename=f"{query}/{img}")
            for img in os.listdir(folder_path)
            if img.lower().endswith(('jpg', 'jpeg', 'png', 'gif'))
        ]

    return render_template('index.html', images=images)

# Serve images from the static folder
@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory('static', filename)

if __name__ == '__main__':
    app.run(debug=True)
