document.addEventListener('DOMContentLoaded', function () {
    const csrfToken = document.querySelector('meta[name="csrf-token"]')?.getAttribute('content');
    const deleteButtons = document.querySelectorAll('.delete-analysis');

    deleteButtons.forEach(function (button) {
        button.addEventListener('click', function () {
            const analysisId = button.getAttribute('data-id');
            if (confirm('Delete this analysis?')) {
                fetch(`/analysis/${analysisId}/delete`, {
                    method: 'POST',
                    headers: {
                        'X-Requested-With': 'XMLHttpRequest',
                        'X-CSRFToken': csrfToken || ''
                    }
                })
                    .then(function (response) {
                        return response.json();
                    })
                    .then(function (data) {
                        if (data.success) {
                            window.location.reload();
                        }
                    });
            }
        });
    });

    const progressBar = document.getElementById('ats-progress-bar');
    if (progressBar) {
        const score = parseFloat(progressBar.getAttribute('aria-valuenow') || '0');
        progressBar.style.width = score + '%';
    }
});
