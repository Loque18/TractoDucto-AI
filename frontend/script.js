// --- Main Application Script ---
// Import all modules
import { loadGoogleMaps, displayPoints } from './js/maps.js';
import { loadDescriptiveData, loadPredictiveData, loadPointDescriptiveData } from './js/api.js';
import { drawMetricChart } from './js/charts.js';
import {
    determineModeFromDate,
    setMode,
    showPointInfo,
    clearPointInfo,
    showPointAnalytics,
    hidePointAnalytics
} from './js/ui.js';

// --- Global State ---
let currentMode = 'descriptive';

// --- Flatpickr Initialization ---
flatpickr("#fecha-picker", {
    dateFormat: "d/m/Y",
    defaultDate: "today",
    locale: "es",
    maxDate: new Date().fp_incr(7), // Limit to 7 days from today
    onChange: function(selectedDates, dateStr, instance) {
        // Automatically determine mode based on selected date
        const selectedDate = selectedDates[0];
        const detectedMode = determineModeFromDate(selectedDate);

        setMode(detectedMode);
        currentMode = detectedMode;
        loadPointData();
    }
});

// --- Main Data Loading Function ---
async function loadPointData() {
    try {
        const selectedDate = document.getElementById("fecha-picker").value;
        console.log(`Loading ${currentMode} data for date: ${selectedDate}`);
        
        // Clear point info when loading new data
        clearPointInfo();
        hidePointAnalytics();
        
        // Route to appropriate mode handler
        let pointData;
        if (currentMode === 'descriptive') {
            pointData = await loadDescriptiveData(selectedDate);
        } else {
            pointData = await loadPredictiveData(selectedDate);
        }

        // Display points on map with click handler
        displayPoints(pointData, onPointClick);
        
    } catch (error) {
        console.error("Error loading point data:", error);
        alert("Error cargando datos: " + error.message);
    }
}

// --- Point Click Handler ---
async function onPointClick(point) {
    try {
        // Show loading state
        showPointInfo(point);
        showPointAnalytics(point);

        // Load detailed data for this specific point
        const selectedDate = document.getElementById("fecha-picker").value;
        const detailedPointData = await loadPointDescriptiveData(point.point_id, selectedDate);

        // Update UI with real point data (7-day time series)
        // Show the first day's data in the info panel
        const currentDayData = detailedPointData[0] || point;
        showPointInfo(currentDayData);
        showPointAnalytics(currentDayData, detailedPointData); // Pass full time series

        // Draw chart with time series data
        drawMetricChart(currentDayData, 'rainfall_daily_mm', 'mm', detailedPointData);

        console.log("Point data loaded:", detailedPointData);

    } catch (error) {
        console.error("Error loading point details:", error);
        // Fallback to showing point data
        showPointInfo(point);
        showPointAnalytics(point);
        drawMetricChart(point, 'rainfall_daily_mm', 'mm');
    }
}

// --- Initialize Application ---
document.addEventListener('DOMContentLoaded', () => {
    // Initialize Google Maps
    loadGoogleMaps();
    
    // Hide analytics section initially - only show when point is selected
    hidePointAnalytics();
    
    // Set up callback to load points when map is ready
    window.onMapReady = () => {
        loadPointData();
    };
});