// palette display system

let allPalettes = []; // Array to hold all loaded palette data from localStorage
let currentSort = "newest"; // Current sorting method - defaults to showing newest palettes first

// Page initialisation - automatically runs when browser finishes loading the page
window.onload = function() {
    loadAllPalettes(); // Call function to load and display all saved palettes
    // This ensures palettes appear immediately when user visits the page
};


// Main palette loading function - retrieves data from browser storage and displays it
function loadAllPalettes() {
    console.log("loadAllPalettes called"); // Debug message to track function execution - remember these were added because something wasn't working and I had to check the console log
    allPalettes = getPalettesFromStorage(); // Get all saved palettes from localStorage
    // getPalettesFromStorage() returns an array of palette objects or empty array if none exist
    console.log("Loaded palettes:", allPalettes); // Show what data was actually loaded
    console.log("Number of palettes:", allPalettes.length); // Count how many palettes were found
    displayPalettes(); // Call function to actually show the palettes on the page
}

// Palette display controller - manages showing palettes or empty state
function displayPalettes() {
    console.log("displayPalettes called with", allPalettes.length, "palettes"); // Debug info - added because something wasn't working and I needed to check the console log
    const grid = document.getElementById("paletteGrid"); // Get the container where palette cards will go
    const emptyState = document.getElementById("emptyState"); // Get the "no palettes" message element
    
    // Check if no palettes exist - show empty state instead of trying to display nothing
    if (allPalettes.length === 0) {
        console.log("No palettes found, showing empty state"); // Debug message
        grid.style.display = "none"; // Hide the palette grid container
        emptyState.style.display = "block"; // Show the "no palettes saved yet" message
        return; // Exit function early - no need to process empty array
    }

    console.log("Displaying palettes"); // Debug message when palettes exist - addded this because something wasn't working... 

    // Palettes to show - hide empty state and show grid
    grid.style.display = "grid"; // Show the palette grid container (CSS Grid layout)
    emptyState.style.display = "none"; // Hide the empty state message
    
    // Sort palettes according to current sorting preference
    const sortedPalettes = sortPalettesByMethod(allPalettes, currentSort);
    // This returns a new array sorted by newest, oldest, author name, or dominant emotion
    
    // Clear any existing palette cards and add new ones - creates the palettes/palette cards seen on palettes.html
    grid.innerHTML = ""; // Remove all existing HTML content from the grid
    sortedPalettes.forEach((palette, index) => {
        // Loop through each palette in the sorted array

        const card = createPaletteCard(palette, index); // Generate HTML card for this palette
        grid.appendChild(card); // Add the card element to the grid container
    });
}

// Palette card builder - creates the HTML structure for displaying a single author's palette
function createPaletteCard(palette, index) {
    const card = document.createElement("div"); // Create a new div element to hold the card
    card.className = "palette-card"; // Apply CSS class for card styling
    
    // Extract the most important colours from the palette (limit to 5 for clean display)
    const dominantColors = palette.palette ? palette.palette.slice(0, 5) : ["#cccccc"];
    // If palette.palette exists, take first 5 colours; otherwise use grey as fallback

    
    // Build the complete HTML structure for this palette card
    card.innerHTML = `
        <div class="card-header">
            <h3 class="author-name">${escapeHtml(palette.author)}</h3>
            <span class="date-created">${formatDate(palette.timestamp)}</span>
        </div>
        
        <div class="color-swatches">
            ${dominantColors.map(color => 
                `<div class="color-swatch" 
                      style="background-color: ${color};" 
                      data-hex="${color}"
                      onclick="copyToClipboard('${color}')">
                 </div>`
            ).join('')}
        </div>
        
        <div class="emotion-info">
            <div class="dominant-emotion">
                Primary: ${escapeHtml(palette.dominant_emotion)} 
            </div>
            <div class="emotion-list">
                ${createEmotionList(palette.emotions)}
            </div>
        </div>
        
        <div class="card-actions">
            <button class="action-btn" onclick="selectForComparison(${index})">Compare</button>
            <button class="action-btn" onclick="exportPalette(${index})">Export</button>
            <button class="action-btn" onclick="deletePalette(${index})">Delete</button>
        </div>
    `;
    // Remember - wasn't able to leave comments in the backticks... 
    // escapeHtml() prevents malicious code injection by converting special characters
    // dominantColors.map() transforms each colour into HTML div elements
    
    return card; // Return the completed card element ready to be added to the page
}

// Emotion list builder - creates HTML display of an author's emotional profile
function createEmotionList(emotions) {
    // Check if emotions data exists and has content
    if (!emotions || Object.keys(emotions).length === 0) { // Checks if emotions object is empty (has no emotion properties)
    
        // If no emotions or empty object, return fallback message
        return '<div class="emotion-item"><span>No emotions detected</span></div>';
    }
    
    // Process emotions to show only the most significant ones
    const topEmotions = Object.entries(emotions)
        .sort(([,a], [,b]) => b - a)
        // Sort by count (second element of each pair) in descending order
        // ([,a], [,b]) destructures arrays, ignoring first element (emotion name), using second (count)
        .slice(0, 4);
        // Take only top 4 emotions to avoid cluttering the display
    
    // Transform emotion data into HTML elements
    return topEmotions.map(([emotion, count]) => `
        <div class="emotion-item">
            <span>${escapeHtml(emotion)}</span>
            <span>${count}</span>
        </div>
    `).join("");
}

// Sorting system - organises palettes by different criteria
function sortPalettesByMethod(palettes, method) {
    const sorted = [...palettes]; // Create copy of array to avoid modifying original
    // Spread operator (...) creates shallow copy so don't accidentally change allPalettes
    // Example:
    // allPalettes = [{author: "Austen"}, {author: "Dickens"}]
    // WITHOUT spread: sorted = allPalettes (both point to same array)
    // WITH spread: sorted = [...allPalettes] (creates new array with same contents)
    // 
    // If we then do: sorted.sort() - this modifies the array
    // WITHOUT spread: allPalettes gets modified too - bad... 
    // WITH spread: only sorted gets modified, allPalettes stays unchanged - good... 
    
    // Use switch statement to handle different sorting methods
    switch (method) {
        case "newest":
            return sorted.sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));
            // Convert timestamp strings to Date objects for comparison
            // b - a gives descending order (newest first)
            
        case "oldest":
            return sorted.sort((a, b) => new Date(a.timestamp) - new Date(b.timestamp));
            // a - b gives ascending order (oldest first)
            
        case "author":
            return sorted.sort((a, b) => a.author.localeCompare(b.author));
            // localeCompare() does proper alphabetical sorting considering locale rules - built in javascript method
            // Handles accented characters and case properly
            
        case "emotion":
            return sorted.sort((a, b) => a.dominant_emotion.localeCompare(b.dominant_emotion));
            // Sort alphabetically by the primary emotion type
            
        default:
            return sorted; // Return unsorted copy if method not recognised
    }
}

// Sort control handler - responds to user changing the sort dropdown
function sortPalettes() {
    const select = document.getElementById("sortSelect"); // Get the dropdown element
    currentSort = select.value; // Update global sort preference to selected value
    displayPalettes(); // Re-display palettes with new sorting applied
    // This triggers complete re-render of the palette grid with new order
}

// Palette persistence system - saves new palette data (called from main analysis page)
function savePalette(paletteData) {
    const palettes = getPalettesFromStorage(); // Get existing palettes from browser storage
    
    // Create enhanced palette object with metadata
    const newPalette = {
        ...paletteData, // Copy all properties from the provided palette data
        id: Date.now(), // Add unique ID using current timestamp in milliseconds
        timestamp: new Date().toISOString() // Add ISO timestamp for sorting and display
        // toISOString() gives format like "2023-07-29T15:30:45.123Z"
    };
    
    // Check if palette already exists for this author (update vs create new)
    const existingIndex = palettes.findIndex(p => p.author === newPalette.author);
    // findIndex() returns array position of first matching element, or -1 if not found
    
    if (existingIndex !== -1) {
        // Author already has a palette - update the existing one
        palettes[existingIndex] = newPalette; // Replace old palette with new one
        showNotification(`Updated palette for ${newPalette.author}`); // Inform user of update
    } else {
        // New author - add palette to the collection
        palettes.push(newPalette); // Add new palette to end of array
        showNotification(`Saved palette for ${newPalette.author}`); // Inform user of creation
    }
    
    savePalettesToStorage(palettes); // Persist updated palette collection to localStorage
    
    // Refresh display if currently on palettes page
    if (document.getElementById("paletteGrid")) {
        // Check if palette grid exists (indicates we're on the palettes page)
        loadAllPalettes(); // Reload and redisplay all palettes to show changes
    }
}

// Data retrieval from browser storage - loads saved palettes
function getPalettesFromStorage() {
    try {
        const saved = localStorage.getItem("authorPalettes"); // Attempt to get saved data
        // localStorage.getItem() returns string data or null if key doesn't exist
        return saved ? JSON.parse(saved) : []; 
        // If data exists, parse JSON string back to JavaScript object/array
        // If no data, return empty array as safe fallback
    } catch (error) {
        // Handle corrupted data or storage errors
        console.error("Error loading palettes:", error); // Log error for debugging
        return []; // Return empty array so app continues working
    }
}

// Data persistence to browser storage - saves palette collection
// --- So save palettes to browser's localStorage so they persist between page visits
// Without this, all saved palettes would disappear when user closes the webpage
function savePalettesToStorage(palettes) {
    try {
        localStorage.setItem("authorPalettes", JSON.stringify(palettes));
        // Convert JavaScript array/objects to JSON string for storage
        // localStorage can only store strings, not complex objects
    } catch (error) {
        // Handle storage quota exceeded or other storage errors
        console.error("Error saving palettes:", error); // Log for debugging
        showNotification("Error saving palette", "error"); // Inform user of problem
    }
}

// Clipboard system - copies colour codes when user clicks colour swatches
function copyToClipboard(color) {
    if (navigator.clipboard) {
        // Use modern Clipboard API if available (newer browsers)
        navigator.clipboard.writeText(color).then(() => {
            // Successfully copied using modern API
            showNotification(`Copied ${color}`); // Show success message
        }).catch(() => {
            // Modern API failed - fall back to older method
            fallbackCopy(color);
        });
    } else {
        // Browser doesn't support modern Clipboard API - use fallback immediately
        fallbackCopy(color);
    }
}

// Palette deletion - removes individual palette from collection - when clicking delete
function deletePalette(index) {
    const palettes = getPalettesFromStorage(); // Get current palette collection
    const palette = palettes[index]; // Get the specific palette to delete
    
    // Ask user for confirmation before permanent deletion
    if (confirm('Delete palette for "${palette.author}"?')) {
        // User confirmed deletion
        palettes.splice(index, 1); // Remove 1 element at position "index"
        // splice() modifies original array by removing elements
        savePalettesToStorage(palettes); // Save updated collection to storage
        loadAllPalettes(); // Refresh display to remove deleted palette
        showNotification("Deleted ${palette.author}'s palette"); // Confirm deletion
    }
    // If user cancels, nothing happens - palette remains unchanged
}

// Single palette export - downloads individual palette as JSON file
function exportPalette(index) {
    const palettes = getPalettesFromStorage(); // Get all palettes
    const palette = palettes[index]; // Get specific palette to export
    
    // Convert palette object to formatted JSON string
    const dataStr = JSON.stringify(palette, null, 2);
    // null, 2 parameters add proper indentation for readable JSON
    
    // Create downloadable file from JSON data
    const dataBlob = new Blob([dataStr], {type: "application/json"});
    // Blob creates file-like object that browser can download
    
    // Create temporary download link and trigger download
    const link = document.createElement("a"); // Create invisible link element
    link.href = URL.createObjectURL(dataBlob); // Create download URL for the blob
    link.download = '${palette.author.replace(/[^a-z0-9]/gi, "_")}_palette.json';
    // Set filename, replacing special characters with underscores for compatibility
    // /[^a-z0-9]/gi regex matches any non-alphanumeric character
    link.click(); // Programmatically click link to trigger download
    
    showNotification("Exported ${palette.author}'s palette"); // Confirm export
}

// Bulk export - downloads all palettes as single JSON file
function exportPalettes() {
    const palettes = getPalettesFromStorage(); // Get all saved palettes
    
    // Check if there's anything to export
    if (palettes.length === 0) {
        showNotification('No palettes to export', 'error'); // Inform user nothing to export
        return; 
    }
    
    // Create formatted JSON of entire palette collection
    const dataStr = JSON.stringify(palettes, null, 2); // Pretty-printed JSON
    const dataBlob = new Blob([dataStr], {type: "application/json"}); // Create file blob
    
    // Generate download with date-stamped filename
    const link = document.createElement('a');
    link.href = URL.createObjectURL(dataBlob);
    link.download = 'author_palettes_${new Date().toISOString().split("T")[0]}.json';
    // toISOString().split('T')[0] extracts just the date part (YYYY-MM-DD)
    link.click(); // Trigger download
    
    showNotification("Exported ${palettes.length} palettes"); // Confirm with count
}

// Data destruction - removes all saved palettes permanently
function clearAllPalettes() {
    // Double-check with user before irreversible action
    if (confirm("Delete all palettes? This cannot be undone.")) {
        localStorage.removeItem("authorPalettes"); // Delete entire storage key
        // This completely removes the data - cannot be recovered
        loadAllPalettes(); // Refresh display (will show empty state)
        showNotification("All palettes cleared"); // Confirm mass deletion
    }
}

// Comparison system - tracks palettes selected for side-by-side comparison - not really working right now
let selectedForComparison = []; // Array to hold indices of selected palettes

function selectForComparison(index) {
    const palette = allPalettes[index]; // Get palette data for user feedback
    
    // Check if this palette is already selected for comparison
    if (selectedForComparison.includes(index)) {
        // Already selected - remove it from comparison
        selectedForComparison = selectedForComparison.filter(i => i !== index);
        // filter() creates new array excluding the specified index
        showNotification("Removed ${palette.author} from comparison");
    } else if (selectedForComparison.length < 2) {
        // Not selected and we have room for more - add it
        selectedForComparison.push(index); // Add index to selection array
        showNotification("Added ${palette.author} to comparison");
    } else {
        // Already have 2 palettes selected - can't add more
        showNotification("Can only compare 2 palettes at once", "error");
        return; 
    }
    
    // If we now have exactly 2 palettes selected, automatically show comparison
    if (selectedForComparison.length === 2) {
        setTimeout(() => showComparison(), 500); // slight delay for better UX - waits 500ms before showing comparison modal
    }
}

// Comparison modal display - shows side-by-side palette comparison
function showComparison() {
    const modal = document.getElementById("compareModal"); // Get modal container
    const content = document.getElementById("compareContent"); // Get content area
    
    // Get the two selected palettes
    const palette1 = allPalettes[selectedForComparison[0]]; // First selected palette
    const palette2 = allPalettes[selectedForComparison[1]]; // Second selected palette
    
    // Build comparison HTML showing both palettes side by side
    content.innerHTML = `
        <div class="comparison-grid">
            <div class="comparison-card">
                <h4>${escapeHtml(palette1.author)}</h4>
                <div class="comparison-colors">
                    ${palette1.palette.slice(0, 5).map(color => 
                        `<div class="comparison-color" style="background-color: ${color}"></div>` // backticks fixed issue for comparison modal - used ' ' initially... 
                    ).join("")}
                </div>
                <p><strong>Dominant:</strong> ${escapeHtml(palette1.dominant_emotion)}</p>
                <p><strong>Total Emotions:</strong> ${Object.keys(palette1.emotions || {}).length}</p>
            </div>
            
            <div class="comparison-card">
                <h4>${escapeHtml(palette2.author)}</h4>
                <div class="comparison-colors">
                    ${palette2.palette.slice(0, 5).map(color => 
                        `<div class="comparison-color" style="background-color: ${color}"></div>`
                    ).join('')}
                </div>
                <p><strong>Dominant:</strong> ${escapeHtml(palette2.dominant_emotion)}</p>
                <p><strong>Total Emotions:</strong> ${Object.keys(palette2.emotions || {}).length}</p>
            </div>
        </div>
        
        <div style="margin-top: 1rem; text-align: center;">
            <button class="btn btn-secondary" onclick="closeCompareModal()">Close Comparison</button>
        </div>
    `;
    // Template creates two-column layout showing key info about each palette
    
    modal.classList.add("active"); // Make modal visible by adding CSS class
}

// Modal closure - hides comparison modal and resets selection (Reminder: modal = a popup window that appears over the main page.)
function closeCompareModal() {
    document.getElementById("compareModal").classList.remove("active"); // Hide modal
    selectedForComparison = []; // Clear selection array for next comparison
}

// User notification system - shows temporary messages
function showNotification(message, type = "success") {
    const notification = document.getElementById("notification"); // Get notification element
    const messageEl = document.getElementById("notificationMessage"); // Get message text element
    
    messageEl.textContent = message; // Set the message text
    notification.className = "notification show ${type}"; // Apply CSS classes for styling and visibility
    
    // Automatically hide notification after 3 seconds
    setTimeout(() => {
        hideNotification(); // Call hide function after delay
    }, 3000); // 3000 milliseconds = 3 seconds
}

// Notification dismissal - hides the notification message
function hideNotification() {
    document.getElementById("notification").classList.remove("show");
}

// Date formatting utility - converts timestamps to human-readable format
function formatDate(timestamp) {
    if (!timestamp) return "Unknown"; // Handle missing timestamp gracefully
    
    const date = new Date(timestamp); // Convert timestamp string to Date object
    const now = new Date(); // Get current date/time for comparison
    const diffTime = Math.abs(now - date); // Calculate absolute time difference
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));
    // Convert milliseconds to days: 1000ms * 60s * 60min * 24hr = 1 day in milliseconds, math.ceil() rounds up to nearest whole day
    
    // Return contextual description based on how long ago
    if (diffDays === 1) return "Today";
    if (diffDays === 2) return "Yesterday";
    if (diffDays <= 7) return "${diffDays} days ago"; // Within last week
    
    return date.toLocaleDateString(); // For older dates, show actual date - toLocaleDateString() formats according to user's locale settings
}

// Security function - prevents XSS attacks by escaping HTML characters
function escapeHtml(text) {
    const div = document.createElement("div"); // Create temporary div element
    div.textContent = text; // Set as text content (automatically escapes HTML)
    return div.innerHTML; // Return the escaped HTML
    // converts '<script>' to '&lt;script&gt;' making it safe to display
}

// redirects to palettes page from other parts of the application
function redirectToPalettes() {
    window.location.href = "palettes.html"; // Change browser location to palettes page
}