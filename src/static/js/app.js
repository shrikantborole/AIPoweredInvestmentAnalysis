const form = document.getElementById("investmentForm");

form.addEventListener("submit", async function (event) {
    event.preventDefault();

    const button = document.getElementById("submitBtn");
    const status = document.getElementById("status");
    const results = document.getElementById("results");

    const profile = {
        name: document.getElementById("name").value.trim(),
        age: Number(document.getElementById("age").value),
        horizon: Number(document.getElementById("horizon").value),
        income: Number(document.getElementById("income").value),
        goal: document.getElementById("goal").value
    };

    if (
        profile.age < 18 || profile.age > 100 ||
        profile.horizon < 1 || profile.horizon > 100 ||
        profile.income <= 0
    ) {
        status.textContent = "Please enter valid age, horizon and income.";
        status.classList.remove("hidden");
        status.classList.add("error");
        return;
    }

    button.disabled = true;
    button.textContent = "Analyzing your profile...";
    results.classList.add("hidden");
    status.classList.remove("hidden", "error");
    status.textContent =
        "⏳ Our AI agents are analyzing your financial profile. Please wait...";

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(profile)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to generate investment plan.");
        }

        displayResults(data, profile);
        status.classList.add("hidden");
        results.classList.remove("hidden");
        results.scrollIntoView({ behavior: "smooth" });

    } catch (error) {
        status.textContent = "❌ " + error.message;
        status.classList.remove("hidden");
        status.classList.add("error");

    } finally {
        button.disabled = false;
        button.textContent = "Generate Investment Plan";
    }
});


function displayResults(data, profile) {
    document.getElementById("resultName").textContent = profile.name;
    document.getElementById("riskProfile").textContent =
        data.risk_profile || "Not available";

    // Parse allocations such as "Stocks: 80%" from the API response.
    const allocation = data.allocation || "";
    document.getElementById("allocationText").textContent = allocation;

    const allocationValues = {};

    allocation.split("\\n").forEach(line => {
        const match = line.match(
            /^\\s*([A-Za-z]+)\\s*:\\s*(\\d+(?:\\.\\d+)?)\\s*%/
        );

        if (match) {
            allocationValues[match[1].toLowerCase()] = Number(match[2]);
        }
    });

    const bar = document.getElementById("allocationBar");
    const legend = document.getElementById("allocationLegend");
debugger
    bar.replaceChildren();
    legend.replaceChildren();

    const colors = {
        stocks: "stocks",
        bonds: "bonds",
        cash: "cash"
    };

    Object.entries(allocationValues).forEach(([name, value]) => {
        const segment = document.createElement("div");
        segment.className = colors[name] || "stocks";
        segment.style.width = Math.max(0, value) + "%";
        bar.appendChild(segment);

        const item = document.createElement("span");
        item.className =
            name === "stocks" ? "blue" :
            name === "bonds" ? "green" :
            name === "cash" ? "yellow" : "blue";
        item.textContent = name + " " + value + "%";
        legend.appendChild(item);
    });

    document.getElementById("profileSummary").textContent =
        data.profile_summary || "No profile summary available";

    document.getElementById("etfSuggestions").textContent =
        data.etf_suggestions || "No ETF suggestions available";

    // Render ETF price data.
    const priceTable = document.getElementById("priceTable");
    priceTable.replaceChildren();

    const etfPrices = data.etf_prices || {};

    Object.entries(etfPrices).forEach(([ticker, prices]) => {
        if (
            typeof prices !== "object" ||
            prices === null ||
            Object.keys(prices).length === 0
        ) {
            const row = priceTable.insertRow();
            const cell = row.insertCell();
            cell.colSpan = 3;
            cell.textContent = ticker + ": Price data unavailable";
            return;
        }

        Object.entries(prices).forEach(([date, price]) => {
            const row = priceTable.insertRow();
            row.insertCell().textContent = ticker;
            row.insertCell().textContent = date;

            const numericPrice = Number(price);
            row.insertCell().textContent = Number.isFinite(numericPrice)
                ? "$" + numericPrice.toFixed(2)
                : String(price);
        });
    });

    console.log("FinalSummary" + ":" +  data.summary || "No final summary available")
}
