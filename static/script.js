let chart;

async function generate() {
    const prompt = document.getElementById("prompt").value;
    const button = document.getElementById("generateBtn");
    const spinner = document.getElementById("spinner");
    const warning = document.getElementById("optimizationWarning");

    if (!prompt.trim()) {
        alert("Please enter a prompt.");
        return;
    }

    spinner.style.display = "inline";
    button.disabled = true;

    try {
        const response = await fetch("/generate", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({prompt: prompt})
        });

        const data = await response.json();

        if (data.error) {
            document.getElementById("output").innerText =
                "Error: " + data.error;
        } else {
            document.getElementById("output").innerText =
                "Model Used: " + data.modelUsed + "\n" +
                "Tokens: " + data.tokens + "\n" +
                "Cost: " + data.cost + "\n\n" +
                data.response;

            // 🔥 Prompt Optimization Warning
            if (data.promptOptimized) {
                warning.style.display = "block";
            } else {
                warning.style.display = "none";
            }
        }

    } catch (error) {
        document.getElementById("output").innerText =
            "Error generating response.";
        warning.style.display = "none";
    }

    spinner.style.display = "none";
    button.disabled = false;

    loadStats();
    loadHealth();
    loadProviderAnalytics();
    loadHistory();
}

function copyResponse() {
    const text = document.getElementById("output").innerText;
    navigator.clipboard.writeText(text);
    alert("Response copied!");
}

async function loadStats() {
    try {
        const res = await fetch("/stats");
        const data = await res.json();

        document.getElementById("stats").innerText =
            "Total Requests: " + data.total_requests + "\n" +
            "Total Tokens: " + data.total_tokens + "\n" +
            "Total Cost: " + data.total_cost;
    } catch {
        document.getElementById("stats").innerText =
            "Stats unavailable.";
    }
}

async function loadHealth() {
    try {
        const res = await fetch("/health");
        const data = await res.json();

        let output = "";
        for (const provider in data.providers) {
            const status = data.providers[provider];
            const emoji = status === "healthy" ? "✅ Healthy" : "❌ Unhealthy";
            output += provider + ": " + emoji + "\n";
        }

        document.getElementById("health").innerText = output;
    } catch {
        document.getElementById("health").innerText =
            "Health data unavailable.";
    }
}

async function loadProviderAnalytics() {
    try {
        const res = await fetch("/provider-usage");
        const data = await res.json();

        const labels = [];
        const usageValues = [];
        let breakdownHTML = "";

        for (const provider in data.providers) {
            const p = data.providers[provider];

            labels.push(provider);
            usageValues.push(p.success);

            let successClass = "";
            if (p.success_rate >= 90) {
                successClass = "success-high";
            } else if (p.success_rate >= 70) {
                successClass = "success-medium";
            } else {
                successClass = "success-low";
            }

            breakdownHTML += `
                <div class="cost-card">
                    <strong>${provider}</strong><br>
                    Success: ${p.success}<br>
                    Failures: ${p.fail}<br>
                    Success Rate: <span class="${successClass}">
                        ${p.success_rate}%
                    </span><br>
                    Avg Latency: ${p.avg_latency}s<br>
                    Total Cost: $${p.cost.toFixed(6)}
                </div>
            `;
        }

        document.getElementById("costBreakdown").innerHTML = breakdownHTML;

        const ctx = document.getElementById("usageChart").getContext("2d");

        if (chart) chart.destroy();

        chart = new Chart(ctx, {
            type: "bar",
            data: {
                labels: labels,
                datasets: [{
                    label: "Successful Requests",
                    data: usageValues,
                    backgroundColor: "#3498db",
                    barPercentage: 0.35,
                    categoryPercentage: 0.5
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { display: false }
                },
                scales: {
                    x: { grid: { display: false } },
                    y: { beginAtZero: true }
                }
            }
        });

    } catch {
        document.getElementById("costBreakdown").innerText =
            "Provider analytics unavailable.";
    }
}

async function loadHistory() {
    try {
        const res = await fetch("/history");
        const data = await res.json();

        let html = "";

        data.history.reverse().forEach(item => {
            html += `
                <div class="history-item">
                    <strong>${item.provider}</strong><br>
                    Prompt: ${item.prompt}<br>
                    Cost: ${item.cost}<br>
                    Latency: ${item.timeTaken}s
                </div>
            `;
        });

        document.getElementById("history").innerHTML = html;

    } catch {
        document.getElementById("history").innerText =
            "History unavailable.";
    }
}

// Initial page load
loadStats();
loadHealth();
loadProviderAnalytics();
loadHistory();
