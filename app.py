import json
import os
from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# JSON dosyasının yolu
JSON_FILE = 'tasks.json'

# --- Yardımcı Fonksiyonlar (JSON İşlemleri) ---

def load_tasks():
    """JSON dosyasını okur ve görevleri döndürür."""
    if not os.path.exists(JSON_FILE):
        return []
    try:
        with open(JSON_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return [] # Dosya bozuksa boş liste döndür

def save_tasks(tasks):
    """Görev listesini JSON dosyasına yazar."""
    with open(JSON_FILE, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, indent=4, ensure_ascii=False)

# --- Flask Rotası (Ana Sayfa/JSON Yönetimi) ---

@app.route('/')
def index():
    """Ana sayfa. JSON görevlerini listeler."""
    tasks = load_tasks()
    # Mobil uyumlu tasarım için Bootstrap kullanacağız
    return render_template('json_editor.html', tasks=tasks)

@app.route('/add_task', methods=['POST'])
def add_task():
    """Yeni görev ekler."""
    data = request.form
    new_task = {
        'id': len(load_tasks()) + 1, # Basit ID oluşturma
        'channel': data.get('channel'),
        'date': data.get('date'),
        'start_time': data.get('start_time'),
        'duration_min': int(data.get('duration_min', 0))
    }
    
    tasks = load_tasks()
    tasks.append(new_task)
    save_tasks(tasks)
    
    return redirect(url_for('index'))

@app.route('/delete_task/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    """Belirli bir ID'ye sahip görevi siler."""
    tasks = load_tasks()
    
    # Seçili görevi ID'ye göre listeden çıkar
    tasks = [task for task in tasks if task.get('id') != task_id]
    
    # ID'leri tekrar düzenleyebiliriz, ancak basitlik için şimdilik atlıyorum.
    save_tasks(tasks)
    
    return redirect(url_for('index'))

# --- Diğer Bölümler İçin Placeholder Rotları ---

@app.route('/sensors')
def sensors_view():
    """Bölüm 2: Sensör Verileri Görüntüleme."""
    # Burada sensör okuma ve veriyi template'e gönderme mantığı olacak
    return render_template('sensor_view.html', temperature="25.5°C", humidity="40%")

@app.route('/processes')
def process_manager_view():
    """Bölüm 3: Süreç Yönetimi."""
    # Burada çalışan süreçlerin durumunu alıp template'e gönderme mantığı olacak
    dummy_processes = [
        {'name': 'TV Recorder', 'status': 'Running', 'pid': 1234},
        {'name': 'Sensor Logger', 'status': 'Stopped', 'pid': None}
    ]
    return render_template('process_manager.html', processes=dummy_processes)


if __name__ == '__main__':
    # Raspberry Pi'de dışarıdan erişim için host='0.0.0.0' kullan
    app.run(host='0.0.0.0', port=5000, debug=True)
