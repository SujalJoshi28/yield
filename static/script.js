// static/script.js
document.addEventListener('DOMContentLoaded', function () {
    const sentimentPieChartCanvas = document.getElementById('sentimentChart');
    if (sentimentPieChartCanvas && typeof chartData !== 'undefined') {
        initializeSentimentChart(sentimentPieChartCanvas, chartData);
    }

    // --- Logic for Analytics Page ---
    const barChartCanvas = document.getElementById('sentimentBarChart');
    if (barChartCanvas && typeof chartData !== 'undefined') {
        initializeSentimentBarChart(barChartCanvas, chartData);
    }
});

function initializeSentimentChart(canvasElement, data) {
    const ctx = canvasElement.getContext('2d');
    new Chart(ctx, { /* This function remains the same */ });
}

// MODIFIED: This function now accepts dynamic data
function initializeSentimentBarChart(canvasElement, data) {
    const ctx = canvasElement.getContext('2d');
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: data.labels,
            datasets: [{
                label: 'Comment Count',
                data: data.data,
                backgroundColor: ['#28a745', '#dc3545'],
                borderRadius: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: { y: { beginAtZero: true } }
        }
    });
}