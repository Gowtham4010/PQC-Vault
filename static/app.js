
async function checkBackend() {
    const message = document.getElementById("connection-message");

    message.textContent = "Checking backend connection...";

    try {
        const response = await fetch("/api/health");
        const data = await response.json();

        if (response.ok && data.status === "success") {
            message.textContent = "✓ " + data.message;
        } else {
            message.textContent = "Backend connection failed.";
        }
    } catch (error) {
        message.textContent = "Unable to connect to the backend.";
        console.error("Backend error:", error);
    }
}

function showInfo() {
    alert(
        "PQC-Vault Features:\n\n" +
        "1. Ethereum Wallet Analytics\n" +
        "2. AI Transaction Anomaly Detection\n" +
        "3. Post-Quantum Cryptography Demonstration\n" +
        "4. Secure Authentication"
    );
}
