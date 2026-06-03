document.addEventListener('DOMContentLoaded', () => {
	const sidebarToggle = document.getElementById('sidebarToggle');
	const body = document.body;
	const themeToggle = document.getElementById('themeToggle');

	const currentTheme = localStorage.getItem('theme') || 'light';
	if (currentTheme === 'dark') {
		body.classList.add('dark-mode');
		if (themeToggle) themeToggle.textContent = 'Light Mode';
	}

	if (sidebarToggle) {
		sidebarToggle.addEventListener('click', () => {
			document.querySelector('.sidebar').classList.toggle('active');
		});
	}

	if (themeToggle) {
		themeToggle.addEventListener('click', () => {
			body.classList.toggle('dark-mode');
			const active = body.classList.contains('dark-mode');
			localStorage.setItem('theme', active ? 'dark' : 'light');
			themeToggle.textContent = active ? 'Light Mode' : 'Dark Mode';
		});
	}
});
