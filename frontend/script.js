
const API_URL = "http://127.0.0.1:8000";

async function loadDashboard() {

    try {

        // Fetch traffic data
        const trafficResponse = await fetch(`${API_URL}/traffic`);
        const trafficData = await trafficResponse.json();

        // Fetch ML predictions
        const predictionResponse = await fetch(`${API_URL}/predict`);
        const predictionData = await predictionResponse.json();

        // Fetch diagnosis
        const diagnosisResponse = await fetch(`${API_URL}/diagnose`);
        const diagnosisData = await diagnosisResponse.json();

        // Fetch route optimisation
        const routeResponse = await fetch(`${API_URL}/optimize`);
        const routeData = await routeResponse.json();

        // Fetch SHAP explanations
        const explanationResponse = await fetch(`${API_URL}/explain`);
        const explanationData = await explanationResponse.json();

        const simulationResponse = await fetch(`${API_URL}/simulate`);
        const simulationData = await simulationResponse.json();

        // Dashboard statistics
        const total = trafficData.traffic_data.length;

        const high = predictionData.predictions.filter(
            road => road.congestion === "High"
        ).length;

        const low = total - high;

        document.getElementById("totalRoads").textContent = total;
        document.getElementById("highCongestion").textContent = high;
        document.getElementById("lowCongestion").textContent = low;


        // Display predictions
        document.getElementById("predictionResults").innerHTML =
            predictionData.predictions.map(road => `
                <p>
                    <strong>${road.road_name}</strong> :
                    ${road.congestion} Congestion
                </p>
            `).join("");


        // Display diagnosis
        document.getElementById("diagnosisResults").innerHTML =
            diagnosisData.diagnoses.map(road => `
                <div>
                    <strong>${road.road_name}</strong>
                    <p>${road.possible_causes.join(", ")}</p>
                    <br>
                </div>
            `).join("");


        // Display recommended route
        document.getElementById("routeResults").innerHTML = `
            <p>
                ${routeData.recommended_route.join(" → ")}
            </p>
            <br>
            <p>${routeData.message}</p>
        `;


        // Display SHAP explanations
        document.getElementById("explanationResults").innerHTML =
            explanationData.explanations.map(road => `
                <div>
                    <strong>${road.road_name}</strong>
                    <pre>${JSON.stringify(road.feature_impact, null, 2)}</pre>
                    <br>
                </div>
            `).join("");

        document.getElementById("simulationResults").innerHTML =
            simulationData.scenarios.map(road => `
                <div class="simulation-card">
                    <h3>${road.road_name}</h3>

                    <p>Original Queue:
                        <strong>${road.original_queue}</strong>
                    </p>

                    <p>After Signal Optimization:
                        <strong>${road.after_signal_optimization}</strong>
                    </p>

                    <p>Queue Reduction:
                        <strong>${road.signal_reduction_percent}%</strong>
                    </p>

                    <p>After Route Diversion:
                        <strong>${road.after_route_diversion}</strong>
                    </p>

                    <p>Queue Reduction:
                        <strong>${road.diversion_reduction_percent}%</strong>
                    </p>
                </div>
            `).join("");
        
            // Traffic Intervention Comparison Chart
            const roads = simulationData.scenarios;

            const ctx = document.getElementById("simulationChart");

            new Chart(ctx, {
                type: "bar",

                data: {
                    labels: roads.map(road => road.road_name),

                    datasets: [
                        {
                            label: "Original Queue",
                            data: roads.map(road => road.original_queue),
                            backgroundColor: "#ef4444"
                        },
                        {
                            label: "After Signal Optimization",
                            data: roads.map(road => road.after_signal_optimization),
                            backgroundColor: "#3b82f6"
                        },
                        {
                            label: "After Route Diversion",
                            data: roads.map(road => road.after_route_diversion),
                            backgroundColor: "#22c55e"
                        }
                    ]
                },

                options: {
                    responsive: true,

                    plugins: {
                        title: {
                            display: true,
                            text: "Traffic Queue Comparison"
                        }
                    },

                    scales: {
                        y: {
                            beginAtZero: true,
                            title: {
                                display: true,
                                text: "Number of Vehicles in Queue"
                            }
                        }
                    }
                }
            });

    }

    catch (error) {

        console.error("Dashboard Error:", error);

        document.getElementById("predictionResults").textContent =
            "Unable to load traffic data. Please check the backend.";

    }
}


// Load dashboard
loadDashboard();


async function initializeTrafficMap() {

    const map = L.map("trafficMap").setView(
        [13.035, 80.225],
        12
    );

    // Load OpenStreetMap tiles
    L.tileLayer(
        "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
        {
            attribution: "&copy; OpenStreetMap contributors"
        }
    ).addTo(map);

    // Approximate Chennai road locations for our prototype
    const roads = [
        { name: "Anna Salai", lat: 13.0604, lng: 80.2496 },
        { name: "Mount Road", lat: 13.0580, lng: 80.2480 },
        { name: "Guindy Road", lat: 13.0067, lng: 80.2206 },
        { name: "OMR Road", lat: 12.9716, lng: 80.2460 },
        { name: "Velachery Road", lat: 12.9815, lng: 80.2180 },
        { name: "Airport Road", lat: 12.9941, lng: 80.1709 },
        { name: "Adyar Road", lat: 13.0012, lng: 80.2565 },
        { name: "T Nagar Road", lat: 13.0418, lng: 80.2337 }
    ];

    try {

        const response = await fetch(`${API_URL}/predict`);
        const data = await response.json();

        const diagnosisResponse = await fetch(`${API_URL}/diagnose`);
        const diagnosisData = await diagnosisResponse.json();

        roads.forEach(road => {

            const prediction = data.predictions.find(
                item => item.road_name === road.name
            );

            const isHigh = prediction?.congestion === "High";

            const markerColor = isHigh ? "red" : "green";

            
            const diagnosis = diagnosisData.diagnoses.find(
                item => item.road_name === road.name
            );

            const causes = diagnosis?.possible_causes.join(", ") 
                ?? "No diagnosis available";

            L.circleMarker([road.lat, road.lng], {
                radius: 9,
                color: markerColor,
                fillColor: markerColor,
                fillOpacity: 0.8
            })
            .addTo(map)
            .bindPopup(`
                <b>${road.name}</b><br>
                Congestion: ${prediction?.congestion ?? "Unknown"}<br>
                <b>Possible Causes:</b><br>
                ${causes}
            `);

        });

    } catch (error) {
        console.error("Map loading error:", error);
    }
}

initializeTrafficMap();
