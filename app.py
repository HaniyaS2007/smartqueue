from flask import Flask, render_template, request, redirect, url_for
from models import db, Patient

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///smartqueue.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Create the database
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    patients = Patient.query.all()
    return render_template('index.html', patients=patients)

@app.route('/add', methods=['POST'])
def add_patient():
    name = request.form['name']
    age = request.form['age']
    symptoms = request.form['symptoms']
    phone = request.form['phone']
    new_patient = Patient(name=name, age=age, symptoms=symptoms, phone=phone)
    db.session.add(new_patient)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/attend/<int:id>')
def attend_patient(id):
    patient = Patient.query.get(id)
    if patient:
        patient.status = "Attended"
        db.session.commit()
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete_patient(id):
    patient = Patient.query.get(id)
    if patient:
        db.session.delete(patient)
        db.session.commit()
    return redirect(url_for('index'))

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    patient = Patient.query.get_or_404(id)
    if request.method == 'POST':
        patient.name = request.form['name']
        patient.age = request.form['age']
        patient.symptoms = request.form['symptoms']
        patient.phone = request.form['phone']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('edit.html', patient=patient)



if __name__ == '__main__':
    print("Flask is starting...")
    app.run(debug=True, port=5002)

