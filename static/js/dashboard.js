document.addEventListener('DOMContentLoaded', () => {
	const chartDataElement = document.getElementById('dashboard-data');
	if (!chartDataElement) {
		return;
	}

	const chartData = JSON.parse(chartDataElement.textContent);

	createChart('genderChart', 'pie', {
		labels: chartData.gender_labels,
		datasets: [{ data: chartData.gender_counts, backgroundColor: ['#0d6efd', '#198754'] }]
	});

	createChart('nationalityChart', 'bar', {
		labels: chartData.nationality_labels,
		datasets: [{ data: chartData.nationality_counts, backgroundColor: '#0d6efd' }]
	});

	createChart('growthChart', 'line', {
		labels: chartData.growth_labels,
		datasets: [{
			label: 'New Users',
			data: chartData.growth_counts,
			borderColor: '#0d6efd',
			backgroundColor: 'rgba(13, 110, 253, 0.2)',
			fill: true,
			tension: 0.35
		}]
	});
});

function createChart(elementId, type, data) {
	const context = document.getElementById(elementId);
	if (!context) {
		return;
	}
	new Chart(context, {
		type,
		data,
		options: {
			responsive: true,
			plugins: {
				legend: {
					display: true,
					position: 'bottom'
				}
			}
		}
	});
}
