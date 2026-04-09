// Credit Card Fraud Detection - Enhanced JavaScript

// Utility function to show notifications
function showNotification(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
    alertDiv.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    document.body.appendChild(alertDiv);
    
    setTimeout(() => {
        alertDiv.remove();
    }, 5000);
}

// Form validation
function validatePredictionForm() {
    const inputs = document.querySelectorAll('input[name^="f"]');
    let valid = true;
    
    inputs.forEach(input => {
        if (!input.value) {
            input.style.borderColor = '#e74c3c';
            valid = false;
        } else {
            input.style.borderColor = '';
        }
    });
    
    if (!valid) {
        showNotification('⚠️ Please fill all fields', 'warning');
    }
    
    return valid;
}

// Auto-fill sample data for testing
function fillSampleData() {
    const inputs = document.querySelectorAll('input[name^="f"]');
    inputs.forEach((input, index) => {
        // Generate random sample values
        input.value = (Math.random() * 100 - 50).toFixed(2);
    });
    showNotification('✓ Sample data loaded! Ready to predict.', 'success');
}

// Clear all form inputs
function clearForm() {
    const form = document.querySelector('form');
    if (form) {
        form.reset();
    }
}

// Format metric value
function formatMetric(value) {
    if (typeof value === 'number') {
        return (value * 100).toFixed(2) + '%';
    }
    return value;
}

// Initialize page features
document.addEventListener('DOMContentLoaded', function() {
    // Initialize Bootstrap components
    initializeBootstrapComponents();
    
    // Add keyboard shortcuts
    initializeKeyboardShortcuts();
    
    // Enhance form interactions
    enhanceFormInteractions();
    
    // Add animation on scroll
    animateOnScroll();
});

// Initialize Bootstrap tooltips and popovers
function initializeBootstrapComponents() {
    // Tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Popovers
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
}

// Keyboard shortcuts
function initializeKeyboardShortcuts() {
    document.addEventListener('keydown', function(e) {
        // Ctrl+S to submit form
        if (e.ctrlKey && e.key === 's') {
            e.preventDefault();
            const submitBtn = document.querySelector('button[type="submit"]');
            if (submitBtn) submitBtn.click();
        }
        
        // Ctrl+L to load random data
        if (e.ctrlKey && e.key === 'l') {
            e.preventDefault();
            const loadBtn = document.querySelector('[onclick="loadRandomData()"]');
            if (loadBtn) loadBtn.click();
        }
        
        // Ctrl+D to load legitimate data
        if (e.ctrlKey && (e.key === 'd' || e.key === 'D')) {
            e.preventDefault();
            const legitimateBtn = document.querySelector('[onclick="loadLegitimateData()"]');
            if (legitimateBtn) legitimateBtn.click();
        }
        
        // Ctrl+F to load fraud data
        if (e.ctrlKey && (e.key === 'f' || e.key === 'F')) {
            e.preventDefault();
            const fraudBtn = document.querySelector('[onclick="loadFraudData()"]');
            if (fraudBtn) fraudBtn.click();
        }
    });
}

// Enhance form interactions
function enhanceFormInteractions() {
    const inputs = document.querySelectorAll('.form-control, .form-select');
    
    inputs.forEach(input => {
        // Focus effect
        input.addEventListener('focus', function() {
            this.parentElement.classList.add('border-primary');
        });
        
        input.addEventListener('blur', function() {
            this.parentElement.classList.remove('border-primary');
        });
        
        // Validation on input
        input.addEventListener('input', function() {
            if (this.value) {
                this.style.borderColor = '#27ae60';
            } else {
                this.style.borderColor = '';
            }
        });
    });
}

// Animate elements on scroll
function animateOnScroll() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, {
        threshold: 0.1
    });
    
    document.querySelectorAll('.card, .feature-box').forEach(element => {
        element.style.opacity = '0';
        element.style.transform = 'translateY(20px)';
        element.style.transition = 'all 0.5s ease';
        observer.observe(element);
    });
}

// Real-time metrics update
function updateMetricsLive() {
    setInterval(() => {
        fetch('/metrics')
            .then(response => response.json())
            .then(data => {
                // Update any live metrics on the page
                const metricsContainer = document.querySelector('[data-metrics]');
                if (metricsContainer) {
                    Object.keys(data).forEach(model => {
                        const modelElement = metricsContainer.querySelector(`[data-model="${model}"]`);
                        if (modelElement) {
                            modelElement.textContent = formatMetric(data[model]);
                        }
                    });
                }
            })
            .catch(err => console.error('Error fetching metrics:', err));
    }, 5000);
}

// Copy to clipboard functionality
function copyToClipboard(element) {
    const text = element.textContent;
    navigator.clipboard.writeText(text).then(() => {
        showNotification('✓ Copied to clipboard!', 'success');
    }).catch(err => {
        showNotification('Error copying to clipboard', 'danger');
    });
}

// Smooth scroll to element
function smoothScroll(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth' });
    }
}

// Export data as CSV
function exportModelMetrics() {
    const data = [];
    const headers = ['Model', 'Accuracy', 'Precision', 'Recall', 'F1'];
    
    // Get table data
    const table = document.querySelector('table');
    if (!table) return;
    
    data.push(headers.join(','));
    
    table.querySelectorAll('tbody tr').forEach(row => {
        const cols = row.querySelectorAll('td');
        const rowData = [];
        cols.forEach(col => {
            rowData.push('"' + col.textContent.trim() + '"');
        });
        data.push(rowData.join(','));
    });
    
    const csv = data.join('\n');
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'model-metrics.csv';
    a.click();
    
    showNotification('✓ Metrics exported as CSV', 'success');
}

// Debounce function for search/filter
function debounce(func, wait) {
    let timeout;
    return function(...args) {
        clearTimeout(timeout);
        timeout = setTimeout(() => func.apply(this, args), wait);
    };
}

// Console logging for debugging
const originalLog = console.log;
console.log = function(...args) {
    originalLog.apply(console, args);
    // Could send logs to server for debugging
};

// Export functions for global use
window.showNotification = showNotification;
window.validatePredictionForm = validatePredictionForm;
window.fillSampleData = fillSampleData;
window.clearForm = clearForm;
window.copyToClipboard = copyToClipboard;
window.smoothScroll = smoothScroll;
window.exportModelMetrics = exportModelMetrics;

// ====== Advanced Utility Functions ======

// Get form data as array
function getFormDataAsArray() {
    const inputs = document.querySelectorAll('input[name^="f"]');
    return Array.from(inputs).map(input => parseFloat(input.value || 0));
}

// Get form data as object
function getFormDataAsObject() {
    const inputs = document.querySelectorAll('input[name^="f"]');
    const data = {};
    inputs.forEach((input, index) => {
        data[`f${index}`] = parseFloat(input.value || 0);
    });
    return data;
}

// Calculate form statistics
function calculateFormStats() {
    const inputs = document.querySelectorAll('input[name^="f"]');
    const values = Array.from(inputs).map(i => parseFloat(i.value || 0)).filter(v => !isNaN(v));
    
    return {
        filledCount: Array.from(inputs).filter(i => i.value.trim() !== '').length,
        emptyCount: Array.from(inputs).filter(i => i.value.trim() === '').length,
        total: inputs.length,
        average: values.length > 0 ? (values.reduce((a, b) => a + b) / values.length).toFixed(4) : 0,
        max: values.length > 0 ? Math.max(...values).toFixed(4) : 0,
        min: values.length > 0 ? Math.min(...values).toFixed(4) : 0,
        completionPercent: Math.round((Array.from(inputs).filter(i => i.value.trim() !== '').length / inputs.length) * 100)
    };
}

// Batch update inputs
function batchUpdateInputs(updates) {
    Object.keys(updates).forEach(key => {
        const input = document.querySelector(`input[name="${key}"]`);
        if (input) {
            input.value = updates[key];
        }
    });
    showNotification('✅ Batch update completed!', 'success');
}

// Compare two datasets
function compareDatasets(data1, data2) {
    if (!Array.isArray(data1) || !Array.isArray(data2)) return null;
    
    const differences = [];
    data1.forEach((val, index) => {
        differences.push({
            index: index,
            data1: val,
            data2: data2[index],
            difference: (val - data2[index]).toFixed(4)
        });
    });
    
    return differences;
}

// Generate statistics from dataset
function generateDatasetStats(data) {
    if (!Array.isArray(data)) return null;
    
    const sorted = [...data].sort((a, b) => a - b);
    const sum = data.reduce((a, b) => a + b, 0);
    const mean = sum / data.length;
    const variance = data.reduce((a, b) => a + Math.pow(b - mean, 2), 0) / data.length;
    
    return {
        count: data.length,
        sum: sum.toFixed(4),
        mean: mean.toFixed(4),
        median: sorted[Math.floor(sorted.length / 2)].toFixed(4),
        min: Math.min(...data).toFixed(4),
        max: Math.max(...data).toFixed(4),
        range: (Math.max(...data) - Math.min(...data)).toFixed(4),
        variance: variance.toFixed(4),
        stdDev: Math.sqrt(variance).toFixed(4)
    };
}

// Export advanced functions
window.getFormDataAsArray = getFormDataAsArray;
window.getFormDataAsObject = getFormDataAsObject;
window.calculateFormStats = calculateFormStats;
window.batchUpdateInputs = batchUpdateInputs;
window.compareDatasets = compareDatasets;
window.generateDatasetStats = generateDatasetStats;