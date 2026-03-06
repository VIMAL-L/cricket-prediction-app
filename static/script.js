// Main JavaScript functionality
document.addEventListener('DOMContentLoaded', function() {
    // Handle prediction form submission
    const predictionForm = document.getElementById('predictionForm');

    if (predictionForm) {
        predictionForm.addEventListener('submit', function(e) {
            e.preventDefault();

            const formData = new FormData(predictionForm);

            fetch('', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                const messageDiv = document.getElementById('formMessage');

                if (data.success) {
                    messageDiv.className = 'message success';
                    messageDiv.textContent = data.message;
                    predictionForm.reset();

                    setTimeout(() => {
                        location.reload();
                    }, 1500);
                } else {
                    messageDiv.className = 'message error';
                    messageDiv.textContent = data.message;
                }
            })
            .catch(error => {
                const messageDiv = document.getElementById('formMessage');
                messageDiv.className = 'message error';
                messageDiv.textContent = 'An error occurred. Please try again.';
                console.error('Error:', error);
            });
        });
    }

    // Handle number inputs to ensure valid ranges
    const runsInput = document.getElementById('runs_predicted');
    if (runsInput) {
        runsInput.addEventListener('change', function() {
            if (this.value > 36) this.value = 36;
            if (this.value < 0) this.value = 0;
        });
    }

    const overInput = document.getElementById('over_number');
    if (overInput) {
        overInput.addEventListener('change', function() {
            if (this.value < 1) this.value = 1;
        });
    }

    const runsAdminInput = document.getElementById('runs');
    if (runsAdminInput) {
        runsAdminInput.addEventListener('change', function() {
            if (this.value > 36) this.value = 36;
            if (this.value < 0) this.value = 0;
        });
    }
});

// Utility function to show messages
function showMessage(elementId, message, type) {
    const element = document.getElementById(elementId);
    if (element) {
        element.textContent = message;
        element.className = 'message ' + type;
        element.style.display = 'block';
    }
}

// Hide message after delay
function hideMessage(elementId, delay = 5000) {
    const element = document.getElementById(elementId);
    if (element) {
        setTimeout(() => {
            element.style.display = 'none';
        }, delay);
    }
}
