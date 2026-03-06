// Timer functionality for predictions
document.addEventListener('DOMContentLoaded', function() {
    const timerDisplay = document.getElementById('timerDisplay');
    const timerElement = document.getElementById('timer');
    const submitBtn = document.getElementById('submitBtn');
    const predictionForm = document.getElementById('predictionForm');

    if (!timerDisplay) {
        return;
    }

    let timeLeft = 30;

    function updateTimer() {
        timerElement.textContent = timeLeft;

        if (timeLeft <= 10) {
            timerDisplay.style.backgroundColor = '#f8d7da';
            timerDisplay.style.borderColor = '#f5c6cb';
            timerDisplay.style.color = '#721c24';
        }

        if (timeLeft <= 0) {
            timerDisplay.textContent = 'Prediction Time Closed';
            timerDisplay.style.backgroundColor = '#f8d7da';
            timerDisplay.style.borderColor = '#dc3545';
            timerDisplay.style.color = '#721c24';

            submitBtn.disabled = true;
            submitBtn.style.opacity = '0.5';
            submitBtn.style.cursor = 'not-allowed';

            const inputs = predictionForm.querySelectorAll('input, button');
            inputs.forEach(input => {
                if (input !== submitBtn) {
                    input.disabled = true;
                }
            });

            clearInterval(timerInterval);
        } else {
            timeLeft--;
        }
    }

    const timerInterval = setInterval(updateTimer, 1000);

    updateTimer();
});
