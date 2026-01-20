async function pickWinner(city, displayId) {
    const displayElement = document.getElementById(displayId);
    displayElement.innerHTML = '<span class="loading">Sorteando... 🎲</span>';
    displayElement.className = 'winner-display'; // Reset class
    
    try {
        // Add a small delay for suspense
        await new Promise(r => setTimeout(r, 1000));
        
        const response = await fetch(`/api/winner?city=${encodeURIComponent(city)}`);
        const data = await response.json();
        
        if (response.ok) {
            displayElement.textContent = data.winner;
            displayElement.classList.add('winner-found');
            
            if (data.winner !== "No hay participantes") {
                triggerConfetti(displayElement);
            }
        } else {
            displayElement.textContent = "Error al sortear";
        }
    } catch (error) {
        console.error('Error:', error);
        displayElement.textContent = "Error de conexión";
    }
}

function triggerConfetti(element) {
    // Simple visual feedback (could replace with canvas confetti library if requested)
    element.style.transform = "scale(1.1)";
    setTimeout(() => {
        element.style.transform = "scale(1)";
    }, 200);
}
