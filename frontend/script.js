// --- Main Application Script ---
// Import all modules
import { loadGoogleMaps, displayPoints } from './js/maps.js';
import { loadDescriptiveData, loadPredictiveData, loadPointDescriptiveData, loadPointPredictiveData } from './js/api.js';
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

        // Load detailed data for this specific point based on current mode
        const selectedDate = document.getElementById("fecha-picker").value;
        let detailedPointData;

        if (currentMode === 'descriptive') {
            detailedPointData = await loadPointDescriptiveData(point.point_id, selectedDate);
        } else {
            detailedPointData = await loadPointPredictiveData(point.point_id, selectedDate);
        }

        // Check if we have any meaningful data
        if (detailedPointData && detailedPointData.length > 0) {
            // Update UI with real point data (filtered time series)
            // Show the first day's data in the info panel
            const currentDayData = detailedPointData[0];
            showPointInfo(currentDayData);
            showPointAnalytics(currentDayData, detailedPointData); // Pass filtered time series

            // Draw chart with time series data
            drawMetricChart(currentDayData, 'rainfall_daily_mm', 'mm', detailedPointData);

            console.log(`${currentMode} point data loaded:`, detailedPointData);
        } else {
            // Fallback to basic point data if no detailed data available
            console.warn(`No detailed ${currentMode} data available for point ${point.point_id}`);
            showPointInfo(point);
            showPointAnalytics(point);
            drawMetricChart(point, 'rainfall_daily_mm', 'mm');
        }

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