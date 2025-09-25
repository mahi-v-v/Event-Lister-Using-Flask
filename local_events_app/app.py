from flask import Flask, render_template, request, redirect, url_for
import csv

app = Flask(__name__)

# --- NEW FUNCTION TO ADD AN EVENT ---
@app.route('/add_event', methods=['GET', 'POST'])
def add_event():
    if request.method == 'POST':
        # Get data from the form
        event_name = request.form.get('event_name')
        date = request.form.get('date')
        venue = request.form.get('venue')
        
        # Append the new event to the CSV file
        with open('data.csv', 'a', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow([event_name, date, venue])
            
        # Redirect to the data page to see the new event
        return redirect(url_for('data'))
        
    # If it's a GET request, just show the form
    return render_template('add_event.html')


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/data')
def data():
    events = []
    with open('data.csv', 'r') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)
        for row in reader:
            events.append(row)
    return render_template('data.html', header=header, events=events)

@app.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        guests = request.form.get('guests')
        # --- MODIFIED: Get the selected event from the form ---
        event_name = request.form.get('event') 
        
        # --- MODIFIED: Pass the event_name to the success page ---
        return render_template('success.html', name=name, email=email, guests=guests, event_name=event_name)

    # --- MODIFIED: Read events to pass to the form for the dropdown ---
    events = []
    with open('data.csv', 'r') as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip header row
        for row in reader:
            events.append(row)
            
    # --- MODIFIED: Pass the events list to the form template ---
    return render_template('form.html', events=events)


if __name__ == '__main__':
    app.run(debug=True)

