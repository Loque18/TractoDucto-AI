// --- Charts Module ---
import { Chart, registerables } from 'chart.js';

// Register Chart.js components
Chart.register(...registerables);

let currentChart = null; // Store chart instance

// --- Main Chart Function ---
export function drawChart(chartData) {
    const { 
        data, 
        labels, 
        metric, 
        unit, 
        segmentId, 
        chartType = 'line',
        title 
    } = chartData;
    
    const canvas = document.getElementById('metric-chart');
    const ctx = canvas.getContext('2d');
    
    // Destroy existing chart if it exists
    if (currentChart) {
        currentChart.destroy();
    }
    
    // Get metric configuration
    const metricConfig = getMetricConfig(metric);
    
    // Create chart configuration
    const chartConfig = {
        type: chartType,
        data: {
            labels: labels,
            datasets: [{
                label: `${metricConfig.name} (${unit})`,
                data: data,
                backgroundColor: chartType === 'line' 
                    ? metricConfig.color + '20' 
                    : metricConfig.color,
                borderColor: metricConfig.color,
                borderWidth: chartType === 'line' ? 3 : 1,
                fill: chartType === 'line',
                tension: chartType === 'line' ? 0.4 : 0,
                pointBackgroundColor: chartType === 'line' ? metricConfig.color : undefined,
                pointBorderColor: chartType === 'line' ? '#fff' : undefined,
                pointBorderWidth: chartType === 'line' ? 2 : undefined,
                pointRadius: chartType === 'line' ? 5 : undefined,
                pointHoverRadius: chartType === 'line' ? 7 : undefined,
                borderRadius: chartType === 'bar' ? 4 : undefined,
                borderSkipped: chartType === 'bar' ? false : undefined,
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: title || `${metricConfig.name} - Segmento ${segmentId}`,
                    font: {
                        size: 16,
                        weight: '600'
                    },
                    color: '#374151'
                },
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: metric === 'rain' || metric === 'oil_volume',
                    grid: {
                        color: '#f3f4f6'
                    },
                    ticks: {
                        color: '#6b7280',
                        font: {
                            size: 11
                        }
                    }
                },
                x: {
                    grid: {
                        display: false
                    },
                    ticks: {
                        color: '#6b7280',
                        font: {
                            size: 10
                        },
                        maxTicksLimit: chartType === 'bar' ? 8 : undefined
                    }
                }
            }
        }
    };
    
    // Create the chart
    currentChart = new Chart(ctx, chartConfig);
}

// --- Metric Chart Function ---
export function drawMetricChart(segment, metric, unit, timeSeriesData = null) {
    let chartData;

    if (timeSeriesData && Array.isArray(timeSeriesData)) {
        // Use real API time series data (7-day array)
        chartData = extractTimeSeriesData(timeSeriesData, metric);
    } else {
        // Fallback to mock data generation
        chartData = generateMockTimeSeriesData(segment, metric);
    }

    drawChart({
        data: chartData.values,
        labels: chartData.dates,
        metric: metric,
        unit: unit,
        segmentId: segment.segment_id,
        chartType: 'line',
        title: `${getMetricConfig(metric).name} - Segmento ${segment.segment_id} (7 días)`
    });
}

// Extract time series data from API response array
function extractTimeSeriesData(timeSeriesArray, metric) {
    const dates = [];
    const values = [];

    timeSeriesArray.forEach(dayData => {
        // Format date for display
        const date = new Date(dayData.date);
        dates.push(date.toLocaleDateString('es', { month: '2-digit', day: '2-digit' }));

        // Extract metric value
        let value = null;
        if (metric === 'criticality') {
            // Convert criticality to numeric
            const criticidad = dayData.target?.criticidad;
            if (criticidad) {
                const upper = criticidad.toUpperCase();
                switch (upper) {
                    case 'ALTA': value = 3; break;
                    case 'MEDIA': value = 2; break;
                    case 'BAJA': value = 1; break;
                    case 'NULA': value = 0; break;
                    case 'REPARADO': value = 0; break;
                    default: value = 1; break;
                }
            }
        } else {
            // Get metric from variables
            value = dayData.variables?.[metric] || 0;
        }

        values.push(value);
    });

    return { dates, values };
}

// --- Metric Configuration ---
function getMetricConfig(metric) {
    const configs = {
        rainfall_daily_mm: { name: 'Lluvia Diaria', color: '#3b82f6' },
        rainfall_7d_mm: { name: 'Lluvia 7 días', color: '#1d4ed8' },
        rainfall_15d_mm: { name: 'Lluvia 15 días', color: '#1e40af' },
        rainfall_30d_mm: { name: 'Lluvia 30 días', color: '#1e3a8a' },
        length_m: { name: 'Longitud', color: '#059669' },
        subbase_thickness_cm: { name: 'Espesor Subbase', color: '#7c3aed' },
        stone_thickness_cm: { name: 'Espesor Piedra', color: '#dc2626' },
        criticality: { name: 'Criticidad', color: '#f59e0b' },
        // Legacy support
        rain: { name: 'Lluvia', color: '#3b82f6' },
        temperature: { name: 'Temperatura', color: '#ef4444' },
        oil_volume: { name: 'Galones Crudo', color: '#8b5cf6' }
    };
    return configs[metric] || { name: 'Métrica', color: '#6b7280' };
}

// --- Mock Data Generation (for development) ---
function generateMockTimeSeriesData(segment, metric) {
    const dates = [];
    const values = [];
    const selectedDate = new Date(document.getElementById("fecha-picker").value);
    
    for (let i = 0; i < 7; i++) {
        const currentDate = new Date(selectedDate);
        currentDate.setDate(selectedDate.getDate() + i);
        dates.push(currentDate.toLocaleDateString('es', { month: '2-digit', day: '2-digit' }));
        
        values.push(generateMetricValue(segment, metric, i));
    }
    
    return { dates, values };
}

function generateMetricValue(segment, metric, dayOffset) {
    // Get criticality numeric value (handles both old and new format)
    const getCriticalityValue = (criticidad) => {
        if (!criticidad) return 1;
        const upper = criticidad.toUpperCase();
        switch (upper) {
            case 'ALTA': return 3;
            case 'MEDIA': return 2;
            case 'BAJA': return 1;
            case 'NULA': return 0;
            case 'REPARADO': return 0;
            default: return 1;
        }
    };

    const baseValues = {
        // New API structure
        rainfall_daily_mm: segment.variables?.rainfall_daily_mm || 10,
        rainfall_7d_mm: segment.variables?.rainfall_7d_mm || 50,
        rainfall_15d_mm: segment.variables?.rainfall_15d_mm || 100,
        rainfall_30d_mm: segment.variables?.rainfall_30d_mm || 200,
        length_m: segment.variables?.length_m || 100,
        subbase_thickness_cm: segment.variables?.subbase_thickness_cm || 20,
        stone_thickness_cm: segment.variables?.stone_thickness_cm || 15,
        criticality: getCriticalityValue(segment.target?.criticidad),
        // Legacy support
        rain: segment.variables?.rain_mm || segment.variables?.rainfall_daily_mm || 10,
        temperature: segment.variables?.temperature_c || 28,
        oil_volume: segment.variables?.oil_volume_lt || 350
    };

    const baseValue = baseValues[metric] || 0;
    
    let variation = 0;
    switch (metric) {
        case 'rainfall_daily_mm':
        case 'rain':
            variation = (Math.random() - 0.5) * baseValue * 0.6;
            break;
        case 'rainfall_7d_mm':
        case 'rainfall_15d_mm':
        case 'rainfall_30d_mm':
            variation = (Math.random() - 0.5) * baseValue * 0.4; // Less variation for cumulative
            break;
        case 'length_m':
            variation = (Math.random() - 0.5) * baseValue * 0.1; // Small variation for length
            break;
        case 'subbase_thickness_cm':
        case 'stone_thickness_cm':
            variation = (Math.random() - 0.5) * baseValue * 0.2; // Moderate variation for thickness
            break;
        case 'temperature':
            variation = (Math.random() - 0.5) * 8 + Math.sin(dayOffset * 0.5) * 3;
            break;
        case 'oil_volume':
            variation = (Math.random() - 0.5) * baseValue * 0.3;
            break;
        case 'criticality':
            variation = (Math.random() - 0.5) * 0.8;
            break;
    }
    
    const newValue = baseValue + variation;

    // Apply bounds based on metric type
    if (metric === 'criticality') {
        return Math.max(0, Math.min(3, newValue));
    } else if (metric.includes('rainfall') || metric === 'rain') {
        return Math.max(0, newValue); // Rainfall can't be negative
    } else if (metric.includes('thickness') || metric === 'length_m') {
        return Math.max(0, newValue); // Physical measurements can't be negative
    } else {
        return newValue;
    }
}