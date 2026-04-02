from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/db_pasien'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Pasien(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    umur = db.Column(db.Integer, nullable=False)
    diagnosa = db.Column(db.String(200), nullable=False)
    
    def to_dict(self):
        return {
            'id': self.id,
            'nama': self.nama,
            'umur': self.umur,
            'diagnosa': self.diagnosa
        }
        
with app.app_context():
    db.create_all()
    
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/pasien', methods=['GET', 'POST'])
def kelola_pasien():
    if request.method == 'POST':
        data = request.json
        pasien_baru = Pasien(nama=data['nama'], umur=data['umur'], diagnosa=data['diagnosa'])
        db.session.add(pasien_baru)
        db.session.commit()
        return jsonify({'status': 'sukses'})
    
    else:
        semua_pasien = Pasien.query.all()
        return jsonify([pasien.to_dict() for pasien in semua_pasien])
    
@app.route('/api/pasien/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def ubah_hapus_pasien(id):
    pasien = Pasien.query.get_or_404(id)
    
    if request.method == 'GET':
        return jsonify(pasien.to_dict())
    
    if request.method == 'DELETE':
        db.session.delete(pasien)
        db.session.commit()
        return jsonify({'status': 'dihapus'})
    
    elif request.method == 'PUT':
        data = request.json
        if data.get('nama'):
            pasien.nama = data['nama']
        if data.get('umur'):
            pasien.umur = data['umur']
        if data.get('diagnosa'):
            pasien.diagnosa = data['diagnosa']
        db.session.commit()
        return jsonify({'status': 'diupdate'})
    
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)