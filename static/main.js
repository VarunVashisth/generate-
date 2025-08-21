(function() {
    const btnElem = document.getElementById('btn');
    btnElem && btnElem.addEventListener('click', () => {
        fetch('/get_plot')
            .then(resp => {
                if (!resp.ok) throw new Error(`HTTP error ${resp.status}`);
                return resp.json();
            })
            .then(data => {
                console.log('Received data:', data.fig);
                console.log('Parsed JSON:', JSON.parse(data.fig));
                Plotly.newPlot('external', JSON.parse(data.fig).data, JSON.parse(data.fig).layout);
            })
            .catch(err => console.error('Error:', err));
    });
})();