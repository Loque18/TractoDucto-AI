// --- UI Utilities Module ---
import { drawMetricChart } from './charts.js';

// --- Utility Functions ---
function getCriticalityClass(criticidad) {
    if (!criticidad) return 'low';
    const upper = criticidad.toUpperCase();
    switch (upper) {
        case 'ALTA': return 'high';
        case 'MEDIA': return 'medium';
        case 'BAJA': return 'low';
        case 'NULA': return 'low';
        case 'REPARADO': return 'low';
        default: return 'low';
    }
}

// --- Mode Detection Logic ---
export function determineModeFromDate(selectedDate) {
    const today = new Date();
    today.setHours(0, 0, 0, 0); // Reset time to compare dates only
    
    if (selectedDate <= today) {
        return 'descriptive'; // Past or today = descriptive
    } else {
        return 'predictive'; // Future = predictive
    }
}

export function getDataTypeLabel(dateString) {
    const selectedDate = new Date(dateString);
    const today = new Date();
    today.setHours(0, 0, 0, 0);
    
    if (selectedDate < today) {
        return 'Histórico';
    } else if (selectedDate.getTime() === today.getTime()) {
        return 'Actual';
    } else {
        return 'Predicción';
    }
}

// --- Mode Display (automatic labels) ---
export function setMode(mode) {
    // Update label styles and text
    const descriptiveLabel = document.getElementById('descriptive-label');
    const predictiveLabel = document.getElementById('predictive-label');
    
    // Remove active class from both
    descriptiveLabel.classList.remove('active');
    predictiveLabel.classList.remove('active');
    
    // Add active class to current mode
    if (mode === 'descriptive') {
        descriptiveLabel.classList.add('active');
        descriptiveLabel.innerHTML = '📊 Descriptivo';
        predictiveLabel.innerHTML = '🔮 Predictivo';
    } else {
        predictiveLabel.classList.add('active');
        descriptiveLabel.innerHTML = '📊 Descriptivo';
        predictiveLabel.innerHTML = '🔮 Predictivo';
    }
}

// --- Segment Information Display ---
export function showSegmentInfo(segment) {
    const infoContent = document.querySelector('.info-content');
    const segmentTitle = document.querySelector('.segment-info h3');
    const dataType = getDataTypeLabel(segment.date);
    
    // Update header to show segment ID on the right
    segmentTitle.innerHTML = `
        <div style="display: flex; align-items: center; gap: 10px;">
            <span>Información del Segmento</span>
            <span style="font-size: 12px; font-weight: 500; color: #6b7280; background: #f3f4f6; padding: 4px 8px; border-radius: 4px;">${segment.segment_id}</span>
        </div>
    `;
    
    infoContent.innerHTML = `
        <div class="info-item">
            <div class="info-content-item">
                <span class="info-name">📊 Tipo de datos</span>
                <span class="info-value">${dataType}</span>
            </div>
        </div>
        <div class="info-item">
            <div class="info-content-item">
                <span class="info-name">📅 Fecha</span>
                <span class="info-value">${segment.date}</span>
            </div>
        </div>
        <div class="info-item criticality-${getCriticalityClass(segment.target?.criticidad)}">
            <div class="info-content-item">
                <span class="info-name">⚠️ Criticidad</span>
                <span class="info-value">${segment.target?.criticidad || 'N/A'}</span>
            </div>
        </div>
        <div class="info-item">
            <div class="info-content-item">
                <span class="info-name">🌧️ Lluvia Diaria</span>
                <span class="info-value">${segment.variables?.rainfall_daily_mm?.toFixed(1) || 'N/A'} mm</span>
            </div>
        </div>
        <div class="info-item">
            <div class="info-content-item">
                <span class="info-name">📏 Longitud</span>
                <span class="info-value">${segment.variables?.length_m?.toFixed(1) || 'N/A'} m</span>
            </div>
        </div>
        <div class="info-item">
            <div class="info-content-item">
                <span class="info-name">🏗️ Subbase</span>
                <span class="info-value">${segment.variables?.subbase_thickness_cm?.toFixed(1) || 'N/A'} cm</span>
            </div>
        </div>
        <div class="info-item">
            <div class="info-content-item">
                <span class="info-name">🪨 Piedra</span>
                <span class="info-value">${segment.variables?.stone_thickness_cm?.toFixed(1) || 'N/A'} cm</span>
            </div>
        </div>
    `;
}

export function clearSegmentInfo() {
    const infoContent = document.querySelector('.info-content');
    const segmentTitle = document.querySelector('.segment-info h3');
    
    // Reset header to original state
    segmentTitle.innerHTML = 'Información del Segmento';
    
    infoContent.innerHTML = '<p>Selecciona un segmento en el mapa para ver su información</p>';
}

// --- Segment Analytics ---
export function showSegmentAnalytics(segment, timeSeriesData = null) {
    const analyticsSection = document.querySelector('.analytics-section');
    analyticsSection.style.display = 'flex';

    // Update metrics panel with segment data
    updateMetricsPanel(segment, timeSeriesData);
}

export function hideSegmentAnalytics() {
    const analyticsSection = document.querySelector('.analytics-section');
    analyticsSection.style.display = 'none';
}

function updateMetricsPanel(segment, timeSeriesData = null) {
    const metricsList = document.querySelector('.metrics-list');

    // Only show metrics that have data
    const availableMetrics = getAvailableMetrics(segment);

    metricsList.innerHTML = availableMetrics.map(metric => `
        <li class="metric-item" data-metric="${metric.key}" data-unit="${metric.unit}">
            <span class="metric-name">${metric.icon} ${metric.name}</span>
        </li>
    `).join('');

    // Add click listeners to metric items
    addMetricClickListeners(segment, timeSeriesData);
}

function getAvailableMetrics(segment) {
    const rainfallMetrics = [
        { key: 'rainfall_daily_mm', name: 'Lluvia Diaria', icon: '🌧️', unit: 'mm' },
        { key: 'rainfall_7d_mm', name: 'Lluvia 7 días', icon: '🌧️', unit: 'mm' },
        { key: 'rainfall_15d_mm', name: 'Lluvia 15 días', icon: '🌧️', unit: 'mm' },
        { key: 'rainfall_30d_mm', name: 'Lluvia 30 días', icon: '🌧️', unit: 'mm' }
    ];

    // Filter rainfall metrics that have data
    return rainfallMetrics.filter(metric => {
        return segment.variables?.[metric.key] != null;
    });
}

function addMetricClickListeners(segment, timeSeriesData = null) {
    const metricItems = document.querySelectorAll('.metric-item');

    metricItems.forEach(item => {
        item.addEventListener('click', () => {
            // Remove active class from all items
            metricItems.forEach(i => i.classList.remove('metric-active'));

            // Add active class to clicked item
            item.classList.add('metric-active');

            // Get metric data
            const metric = item.dataset.metric;
            const unit = item.dataset.unit;

            // Draw time-series chart for this metric with real data
            drawMetricChart(segment, metric, unit, timeSeriesData);
        });
    });
}