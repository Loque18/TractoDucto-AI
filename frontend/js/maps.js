// --- Google Maps Module ---

let map;
let roadPoints = [];

// --- Environment Variables ---
const GOOGLE_MAPS_API_KEY = import.meta.env.VITE_GOOGLE_MAPS_API_KEY;

// --- Google Maps Initialization ---
export function loadGoogleMaps() {
    const script = document.createElement('script');
    script.src = `https://maps.googleapis.com/maps/api/js?key=${GOOGLE_MAPS_API_KEY}&callback=initMap`;
    script.async = true;
    script.defer = true;
    document.head.appendChild(script);
}

export function initMap() {
    map = new google.maps.Map(document.getElementById("map"), {
        center: { lat: 3.746525, lng: -71.863551 },
        zoom: 14,
        mapTypeId: google.maps.MapTypeId.SATELLITE
    });
    
    // Enable labels on satellite view
    map.setOptions({
        mapTypeControlOptions: {
            mapTypeIds: ['satellite', 'hybrid']
        }
    });
    
    // Set to hybrid mode (satellite with labels)
    map.setMapTypeId(google.maps.MapTypeId.HYBRID);
    
    // Trigger map ready event so segments can be loaded
    if (window.onMapReady) {
        window.onMapReady();
    }
}

// Make initMap globally available for the Google Maps callback
window.initMap = initMap;

// --- Point Display ---
export function displayPoints(pointData, onPointClick) {
    // Clear existing markers
    roadPoints.forEach(point => {
        if (point.marker) {
            point.marker.setMap(null);
        }
    });
    roadPoints = [];

    // Create new markers (chinchetas)
    pointData.forEach(point => {
        const color = getCriticalityColor(point.target.criticidad);

        // Get the coordinates (real API returns single coordinate object)
        const position = point.coordinates;

        // Create custom marker icon
        const markerIcon = {
            path: google.maps.SymbolPath.BACKWARD_CLOSED_ARROW,
            scale: 8,
            fillColor: color,
            fillOpacity: 1,
            strokeColor: '#ffffff',
            strokeWeight: 2,
            rotation: 180  // Point downward like a pin
        };

        const marker = new google.maps.Marker({
            position: position,
            map: map,
            icon: markerIcon,
            title: `${point.point_id} - ${point.target.criticidad || 'N/A'}`
        });

        // Add click listener
        marker.addListener("click", () => {
            onPointClick(point);
        });

        roadPoints.push({
            ...point,
            marker: marker
        });
    });
}

function getCriticalityColor(criticality) {
    if (!criticality) return '#6b7280'; // Gray for null/undefined

    const upper = criticality.toUpperCase();
    const colors = {
        'ALTA': '#dc2626',     // Red
        'MEDIA': '#f59e0b',    // Orange
        'BAJA': '#16a34a',     // Green
        'NULA': '#6b7280',     // Gray
        'REPARADO': '#06b6d4', // Cyan
        // Legacy support
        'alta': '#dc2626',
        'media': '#f59e0b',
        'baja': '#16a34a'
    };
    return colors[upper] || colors[criticality] || '#6b7280';
}