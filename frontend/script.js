// --- Main Application Script ---
// Import all modules
import { loadGoogleMaps, displaySegments } from './js/maps.js';
import { loadDescriptiveData, loadPredictiveData, loadPointDescriptiveData } from './js/api.js';
import { drawMetricChart } from './js/charts.js';
import { 
    determineModeFromDate, 
    setMode, 
    showSegmentInfo, 
    clearSegmentInfo, 
    showSegmentAnalytics, 
    hideSegmentAnalytics 
} from './js/ui.js';

// --- Global State ---
let currentMode = 'descriptive';

// --- Flatpickr Initialization ---
flatpickr("#fecha-picker", {
    dateFormat: "d/m/Y",
    defaultDate: "today",
    locale: "es",
    onChange: function(selectedDates, dateStr, instance) {
        // Automatically determine mode based on selected date
        const selectedDate = selectedDates[0];
        const detectedMode = determineModeFromDate(selectedDate);
        
        setMode(detectedMode);
        currentMode = detectedMode;
        loadSegmentData();
    }
});

// --- Main Data Loading Function ---
async function loadSegmentData() {
    try {
        const selectedDate = document.getElementById("fecha-picker").value;
        console.log(`Loading ${currentMode} data for date: ${selectedDate}`);
        
        // Clear segment info when loading new data
        clearSegmentInfo();
        hideSegmentAnalytics();
        
        // Route to appropriate mode handler
        let segmentData;
        if (currentMode === 'descriptive') {
            segmentData = await loadDescriptiveData(selectedDate);
        } else {
            segmentData = await loadPredictiveData(selectedDate);
        }
        
        // Display segments on map with click handler
        displaySegments(segmentData, onSegmentClick);
        
    } catch (error) {
        console.error("Error loading segment data:", error);
        alert("Error cargando datos: " + error.message);
    }
}

// --- Segment Click Handler ---
async function onSegmentClick(segment) {
    try {
        // Show loading state
        showSegmentInfo(segment);
        showSegmentAnalytics(segment);

        // Load detailed data for this specific point
        const selectedDate = document.getElementById("fecha-picker").value;
        const pointData = await loadPointDescriptiveData(segment.segment_id, selectedDate);

        // Update UI with real point data (7-day time series)
        // Show the first day's data in the info panel
        const currentDayData = pointData[0] || segment;
        showSegmentInfo(currentDayData);
        showSegmentAnalytics(currentDayData, pointData); // Pass full time series

        // Draw chart with time series data
        drawMetricChart(currentDayData, 'rainfall_daily_mm', 'mm', pointData);

        console.log("Point data loaded:", pointData);

    } catch (error) {
        console.error("Error loading point details:", error);
        // Fallback to showing segment data
        showSegmentInfo(segment);
        showSegmentAnalytics(segment);
        drawMetricChart(segment, 'rainfall_daily_mm', 'mm');
    }
}

// --- Initialize Application ---
document.addEventListener('DOMContentLoaded', () => {
    // Initialize Google Maps
    loadGoogleMaps();
    
    // Hide analytics section initially - only show when segment is selected
    hideSegmentAnalytics();
    
    // Set up callback to load segments when map is ready
    window.onMapReady = () => {
        loadSegmentData();
    };
});