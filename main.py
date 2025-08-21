from flask import Flask, jsonify , render_template
import numpy as np
import plotly.graph_objects as go

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('test.html')

@app.route('/get_plot')
def get_plot():
    # Generate sine wave data
    x = np.linspace(-2 * np.pi, 2 * np.pi, 100)
    y = np.sin(x)
    print("y range:", y.min(), y.max())
    print("Sample y values:", y[::10])
    
    # Create Plotly figure with scatter trace
    fig = go.Figure(data=[go.Scatter(x=x, y=y, mode='lines', line=dict(color='blue'))])
    fig.update_layout(
        title='Sine Wave',
        xaxis_title='X',
        yaxis_title='Y',
        xaxis=dict(range=[-6.5, 6.5], autorange=False),
        yaxis=dict(range=[-1.2, 1.2], autorange=False)
    )
    
    # Convert to JSON and wrap in a dictionary
    json_data = fig.to_json()
    plotly_data = {"fig": json_data}
    
    # Return as JSON response
    return jsonify(plotly_data)

if __name__ == '__main__':
    app.run(debug=True)