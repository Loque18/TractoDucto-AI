// --- API and Data Module ---

const SEGMENT_API_ENDPOINT = import.meta.env.VITE_SEGMENT_API_ENDPOINT;

// --- Utility Functions ---
function convertDateToApiFormat(dateString) {
    // Convert from "d/m/Y" (e.g., "15/01/2024") to "yyyy-mm-dd" (e.g., "2024-01-15")
    if (dateString.includes('/')) {
        const [day, month, year] = dateString.split('/');
        return `${year}-${month.padStart(2, '0')}-${day.padStart(2, '0')}`;
    }
    return dateString; // Already in correct format
}

// --- API Integration ---
export async function loadDescriptiveData(selectedDate) {
    console.log("Loading descriptive (current) road conditions");

    // Convert date format from d/m/Y to yyyy-mm-dd
    const apiDate = convertDateToApiFormat(selectedDate);
    const apiUrl = `${SEGMENT_API_ENDPOINT}/points/descriptive?date=${apiDate}`;

    console.log(`🌐 API URL: ${apiUrl}`);

    const response = await fetch(apiUrl);

    if (!response.ok) {
        throw new Error(`API request failed with status ${response.status}: ${response.statusText}`);
    }

    const overviewData = await response.json();
    console.log("✅ API call successful! Received data for", Object.keys(overviewData).length, "points");

    // Transform overview response to frontend format
    return transformOverviewToPoints(overviewData, selectedDate);
}

// New function to load data for a specific point
export async function loadPointDescriptiveData(pointId, selectedDate) {
    console.log(`🔍 Loading descriptive data for point ${pointId} on ${selectedDate}`);

    // Convert date format from d/m/Y to yyyy-mm-dd
    const apiDate = convertDateToApiFormat(selectedDate);
    const apiUrl = `${SEGMENT_API_ENDPOINT}/points/${pointId}/descriptive?date=${apiDate}`;

    console.log(`🌐 Point API URL: ${apiUrl}`);

    const response = await fetch(apiUrl);

    if (!response.ok) {
        throw new Error(`Point API request failed with status ${response.status}: ${response.statusText}`);
    }

    const data = await response.json();
    console.log(`✅ Point API call successful! Received ${data.length} days of data for point ${pointId}`);

    return data;
}


// Transform overview response to frontend point format
function transformOverviewToPoints(overviewData, selectedDate) {
    console.log("Transforming overview data to points format");

    const points = [];

    // Convert overview object to array of points
    for (const [pointId, pointData] of Object.entries(overviewData)) {
        if (pointData.coordinates && pointData.coordinates.lat && pointData.coordinates.lng) {
            const point = {
                point_id: pointId,
                date: selectedDate,
                coordinates: pointData.coordinates, // Real API returns single coordinate object
                variables: {
                    // Add some default values since overview doesn't include detailed variables
                    rainfall_daily_mm: null,
                    rainfall_7d_mm: null,
                    rainfall_15d_mm: null,
                    rainfall_30d_mm: null,
                    length_m: null,
                    subbase_thickness_cm: null,
                    stone_thickness_cm: null
                },
                target: {
                    criticidad: pointData.criticidad
                }
            };

            points.push(point);
        }
    }

    console.log(`Transformed ${points.length} points`);
    return points;
}

export async function loadPredictiveData(selectedDate) {
    console.log("Loading predictive (forecast) road conditions");

    // Convert date format from d/m/Y to yyyy-mm-dd
    const apiDate = convertDateToApiFormat(selectedDate);
    const apiUrl = `${SEGMENT_API_ENDPOINT}/forecast/predictive/list?date=${apiDate}`;

    console.log(`🌐 Predictive API URL: ${apiUrl}`);

    const response = await fetch(apiUrl);

    if (!response.ok) {
        throw new Error(`Predictive API request failed with status ${response.status}: ${response.statusText}`);
    }

    const overviewData = await response.json();
    console.log("✅ Predictive API call successful! Received data for", Object.keys(overviewData).length, "points");

    // Transform overview response to frontend format
    return transformOverviewToPoints(overviewData, selectedDate);
}

// New function to load predictive data for a specific point
export async function loadPointPredictiveData(pointId, selectedDate) {
    console.log(`🔮 Loading predictive data for point ${pointId} on ${selectedDate}`);

    // Convert date format from d/m/Y to yyyy-mm-dd
    const apiDate = convertDateToApiFormat(selectedDate);
    const apiUrl = `${SEGMENT_API_ENDPOINT}/forecast/predictive/point/${pointId}?date=${apiDate}`;

    console.log(`🌐 Predictive Point API URL: ${apiUrl}`);

    const response = await fetch(apiUrl);

    if (!response.ok) {
        throw new Error(`Predictive Point API request failed with status ${response.status}: ${response.statusText}`);
    }

    const data = await response.json();
    console.log(`✅ Predictive Point API call successful! Received ${data.length} days of forecast data for point ${pointId}`);

    // Filter out entries with null variables or null target
    const filteredData = data.filter(entry =>
        entry.variables !== null &&
        entry.target !== null &&
        entry.variables &&
        entry.target
    );

    console.log(`📊 Filtered to ${filteredData.length} days with actual forecast data (removed ${data.length - filteredData.length} empty entries)`);

    return filteredData;
}


