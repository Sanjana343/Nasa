from flask import Flask, render_template
from simulation import simulate_all  # import simulation function

app = Flask(__name__)

@app.route('/')
def home():
    simulation_results, totals = simulate_all()
    return render_template('index.html', results=simulation_results, totals=totals)

if __name__ == '__main__':
    app.run(debug=True)
