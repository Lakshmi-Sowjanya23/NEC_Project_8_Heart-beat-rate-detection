const ctx = document.getElementById('bpmChart').getContext('2d');

const bpmChart = new Chart(ctx, {
    type: 'line',
    data: {
        labels: [],
        datasets: [{
            label: 'BPM',
            data: [],
            borderColor: 'rgb(56, 189, 248)',
            backgroundColor: 'rgba(56, 189, 248, 0.2)',
            borderWidth: 3,
            tension: 0.4,
            fill: true
        }]
    },
    options: {
        responsive: true,
        animation: false,
        scales: {
            y: {
                beginAtZero: false
            }
        }
    }
});


function updateDashboard() {

    fetch('/data')
        .then(response => response.json())
        .then(data => {

            document.getElementById(
                'status'
            ).innerText = data.status;

            document.getElementById(
                'accuracy'
            ).innerText = data.accuracy + "%";

            document.getElementById(
                'frequency'
            ).innerText = data.frequency + " Hz";

            document.getElementById(
                'bpm'
            ).innerText = data.bpm;

            bpmChart.data.labels = data.history.map(
                (_, index) => index + 1
            );

            bpmChart.data.datasets[0].data =
                data.history;

            bpmChart.update();

        });

}


setInterval(
    updateDashboard,
    1000
);q