// Function to Analyse the Text
function analyseText() {
    document.getElementById("loadingContainer").classList.add("show"); // Show loading spinner

    // Failsafe - hide spinner after 30 seconds no matter what
    setTimeout(() => {
        document.getElementById("loadingContainer").classList.remove("show");
    }, 30000);

    const text = document.getElementById("textInput").value // Get the text input the user typed in
    const fileInput = document.getElementById("upload-file"); // Get the file upload element
    
    // Check if user uploaded a file OR typed text
    if (fileInput.files.length > 0) {
        // User uploaded a file - read the file content
        const selectedFile = fileInput.files[0]; // Get the first file they selected

        // Show loading spinner immediately for file processing
        document.getElementById("loadingContainer").classList.add("show");
    
        const fileReader = new FileReader(); // Create a file reader to read the file content
        
        // This function runs AFTER the file is read
        fileReader.onload = async function(event) {
            let fileContent; // Variable to store the extracted text content

            // Check if it's a PDF file that needs special processing
            if (selectedFile.type === "application/pdf") {
                try {
                    const arrayBuffer = event.target.result; // Get the raw PDF data
                    const pdf = await pdfjsLib.getDocument(arrayBuffer).promise; // Load PDF using PDF.js library
                    fileContent = ''; // Start with empty string to collect text
                    
                    // Extract text from each page of the PDF
                    for (let i = 1; i <= pdf.numPages; i++) {
                        const page = await pdf.getPage(i); // Get each page one by one
                        const textContent = await page.getTextContent(); // Extract text content from page
                        fileContent += textContent.items.map(item => item.str).join(' ') + ' '; // Combine all text pieces
                    }
                } catch (error) {
                    alert("Error reading PDF: " + error.message); // Tell user if PDF reading fails
                    return; // Stop if PDF can't be read
                }
            } else {
                // Handle text files as before (your original code)
                fileContent = event.target.result; // Get the actual text from the file
            }
            
            // Check if file has content
            if (!fileContent.trim()) { // Check if file is empty or contains only spaces
                alert("The file appears to be empty. Please try a different file.");
                return;
            }
            
            /// Send file content to Python backend
            fetch('http://127.0.0.1:5000/analyse', { // Send request to address where Python Flask is listening
                method: 'POST', // POST request to send data
                headers: { // HTTP headers for the request
                    "Content-Type": "application/json", // Tell server we're sending JSON data
                },
                body: JSON.stringify({"text": fileContent}) // Use fileContent instead of text
            })
            .then(response => response.json()) // Convert server response to JSON format
            .then(data => { // Receive the parsed JSON data from Python
                document.getElementById("loadingContainer").classList.remove("show"); // Hide loading spinner when analysis completes

                // Store data and redirect to dashboard
                localStorage.setItem("analysisData", JSON.stringify(data));
                window.location.href = "dashboard.html";
            })
            .catch(error => { // Error handling block to manage loading state if request fails
                document.getElementById("loadingContainer").classList.remove("show"); // Hide loading spinner if error occurs
                alert("Error analysing text: " + error); // Display error message popup to user if analysis request fails
            }); // Close the catch block
        };

        // Read as array buffer for PDFs, text for others
        if (selectedFile.type === "application/pdf") {
            fileReader.readAsArrayBuffer(selectedFile);
        } else {
            fileReader.readAsText(selectedFile);
        }
        return; 

    } else if (!text.trim()) { // text.trim - remove any extra spaces (beginning/end) - (!) if nothing (no text) left after removing space then...
        alert("Please enter some text or upload a file."); // Then alert user to input some actual text or upload a file. 
        return; // stop function and don't do anything else.
    }

    // Send text to Python backend
    fetch('http://127.0.0.1:5000/analyse', { // Send request to address where Python Flask is listening
        method: 'POST', // POST request to send data
        headers: { // HTTP headers for the request
            "Content-Type": "application/json", // Tell server the data format is JSON
        },
        body: JSON.stringify({"text": text}) // Convert JavaScript object to JSON string and send it
    })

    .then(response => response.json()) // Parse HTTP response as JSON
    .then(data => { // Receive parsed data from Python
        document.getElementById("loadingContainer").classList.remove("show"); // Hide loading spinner when analysis completes
    
        // Store data and redirect to dashboard
    localStorage.setItem("analysisData", JSON.stringify(data));
    window.location.href = "dashboard.html";
    })
    .catch(error => { // Handle errors if analysis request fails
        document.getElementById("loadingContainer").classList.remove("show"); // Hide loading spinner if error occurs
        alert("Error analysing text: " + error); // Display error message popup to user if analysis request fails
    });

}



// Function to create HTML showing each character's sentiment
function buildCharacterSentimentHTML(characterSentiments) { 
    let sentimentHTML = ""; // Create empty string to build sentiment display
    for (let character in characterSentiments) { // Loop through each character
        let score = characterSentiments[character]; // Get sentiment score for this character
        sentimentHTML += "<p>" + character + ": " + score + " "; // Add character name and numerical score
        if (score > 0.1) sentimentHTML += "(Positive)"; // Label as positive if score above 0.1
        else if (score < -0.1) sentimentHTML += "(Negative)"; // Label as negative if score below -0.1
        else sentimentHTML += "(Neutral)"; // Label as neutral for scores between -0.1 and 0.1
        sentimentHTML += "</p>"; // Close the paragraph tag
    }
    return sentimentHTML; // Return completed HTML string
}

function createSentimentChart(characterSentiments) {
    console.log("Chart function called with:", characterSentiments); // Debug line to check if function is called
    const canvas = document.getElementById("sentimentChart"); // Get the canvas element
    const drawingTool = canvas.getContext("2d"); // Get the drawing tool to create charts on the canvas

    // Prepare data for the chart
    const characterNames = []; // Array to store character names
    const sentimentScores = []; // Array to store their sentiment scores

    // Fill the arrays with data
    for (let character in characterSentiments) {
        characterNames.push(character); // Add character name
        sentimentScores.push(characterSentiments[character]); // Add their sentiment score
    }
}

function createSentimentPieChart(overallSentiment) {
    const canvas = document.getElementById("sentimentPieChart"); // 
    const drawingTool = canvas.getContext("2d"); // Get the drawing tool to create charts on the canvas
}

// Doughnut Chart
function createCharacterDoughnutChart(characterData) { 
    const canvas = document.getElementById("characterDoughnutChart");
    const drawingTool = canvas.getContext("2d"); // Get the drawing tool to create charts on the canvas

    const characterNames = Object.keys(character_count);
    const characterCounts = Object.values(character_count);
}


function createDynamicColourBar(drawingTool, data) {
    // Create a colour map that matches color names to their actual hex codes
    const actualColours = {
        "red": "#dc2626",
        "blue": "#2563eb", 
        "green": "#16a34a",
        "yellow": "#eab308",
        "purple": "#7c3aed",
        "orange": "#ea580c",
        "pink": "#ec4899",
        "brown": "#92400e",
        "black": "#1f2937",
        "white": "#f3f4f6",
        "grey": "#6b7280"
    };
    
    // Get the colors that actually appear in the text
    const colourNames = Object.keys(data.colour_symbolism);
    const colourCounts = Object.values(data.colour_symbolism);
    
    // Map each colour name to its actual color
    const barColours = colourNames.map(colourName => actualColours[colourName] || "#6b7280");
    
    return new Chart(drawingTool, {
        type: "bar",
        data: {
            labels: colourNames,  // Colour names like "red", "blue"
            datasets: [{
                label: "Colour Word Frequency",
                data: colourCounts,  // How often each colour appears
                backgroundColor: barColours,  // Each bar gets its actual colour!
                borderColor: "#374151",
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: { y: { beginAtZero: true } },
            plugins: { 
                title: { display: true, text: "Colours Mentioned in Text" },
                legend: { display: false }  // No legend needed - bars are self-explanatory
            }
        }
    });
}

// Creates word cloud showing most frequent words in the text - now runs independently
function createDynamicWordCloud(data) {
    // Set standard dimensions for word cloud
    const width = 800;  // Fixed width for consistency
    const height = 400;  // Fixed height for word cloud display
    
    // Clear any existing word cloud content
    const wordContainer = document.getElementById("wordCloudContainer");
    if (!wordContainer) return; // Exit if container doesn't exist
    wordContainer.innerHTML = ""; // Clear previous content
    
    // Extract words from the analysis data - combine all text sources
    const textSources = [];
    
    // Collect character names (they're important in literature)
    if (data.character_count) {
        Object.keys(data.character_count).forEach(character => {
            // Add each character name multiple times based on how often they appear
            for (let i = 0; i < data.character_count[character]; i++) {
                textSources.push(character);
            }
        });
    }
    
    // Collect theme words (literary themes are key for analysis)
    if (data.literary_themes) {
        Object.entries(data.literary_themes).forEach(([theme, count]) => {
            // Add theme words multiple times based on their importance
            const themeWords = theme.split("_").join(" ").split(" ");
            themeWords.forEach(word => {
                for (let i = 0; i < Math.min(count, 10); i++) { // Cap at 10 to avoid overwhelming
                    textSources.push(word);
                }
            });
        });
    }
    
    // Count how often each word appears
    const wordCounts = {};
    textSources.forEach(word => {
        const cleanWord = word.toLowerCase().trim();
        if (cleanWord.length > 2) { // Only include words longer than 2 characters
            wordCounts[cleanWord] = (wordCounts[cleanWord] || 0) + 1;
        }
    });
    
    // Convert to array format that d3-cloud expects
    const words = Object.entries(wordCounts)
        .sort((a, b) => b[1] - a[1]) // Sort by frequency (highest first)
        .slice(0, 50) // Take top 50 words only
        .map(([word, count]) => ({
            text: word,
            size: Math.max(12, Math.min(60, count * 8)) // Scale size between 12 and 60 pixels
        }));
    
    // Set up the D3 word cloud layout
    const layout = d3.layout.cloud()
        .size([width, height]) // Overall dimensions of the word cloud
        .words(words)// The words to display
        .padding(5) // Space between words
        .rotate(() => Math.random() * 60 - 30) // Random rotation between -30 and +30 degrees
        .font("Arial") // Use Arial font for consistency
        .fontSize(d => d.size) // Font size based on word frequency
        .on("end", drawWordCloud); // Call drawWordCloud when layout calculation is finished
    
    layout.start(); // Begin calculating word positions
    
    // Function that actually draws the words on screen
    function drawWordCloud(words) {
        // Create SVG element to draw the word cloud
        const svg = d3.select("#wordCloudContainer")
            .append("svg")
            .attr("width", width)
            .attr("height", height);
        
        // Create a group element centred in the SVG
        const g = svg.append("g")
            .attr("transform", `translate(${width/2},${height/2})`); // Move to centre of canvas
        
        // Add each word as a text element
        g.selectAll("text")
            .data(words)
            .enter().append("text")
            .style("font-size", d => `${d.size}px`)// Set font size
            .style("font-family", "Arial") // Set font family
            .style("fill", (d, i) => d3.schemeCategory10[i % 10]) // Cycle through 10 different colours
            .attr("text-anchor", "middle") // Centre-align text
            .attr("transform", d => `translate(${d.x},${d.y})rotate(${d.rotate})`) // Position and rotate
            .text(d => d.text) // Set the actual word text
            .style("cursor", "pointer") // Show hand cursor when hovering
            .on("mouseover", function(d) {  // Add hover effect
                d3.select(this).style("opacity", 0.7); // Make word slightly transparent
            })
            .on("mouseout", function(d) {  // Remove hover effect
                d3.select(this).style("opacity", 1); // Restore full opacity
            });
    }
}

// Want to add more charts... 

// Function to display themes and their importance scores
function buildThemesHTML(themes) { 
    let themesHTML = ""; // Create empty string to build themes display
    for (let i = 0; i < themes.length; i++) { // Loop through each theme
        let theme = themes[i]; // Get current theme object

        // Add theme name and importance score as HTML
        themesHTML += "<p><strong>" + theme.theme + "</strong>: " + theme.importance + " (importance)</p>"; 
    }
    return themesHTML; // Return completed HTML string
}

// Function to create HTML showing literary theme counts
function buildLiteraryThemesHTML(literaryThemes) {
    let themesHTML = ""; // Create empty string to build theme display
    for (let theme in literaryThemes) { // Loop through each theme
        let count = literaryThemes[theme]; // Get count for this theme
        themesHTML += "<p><strong>" + theme + ":</strong> " + count + "</p>"; // Add theme name and count as HTML
    }
    return themesHTML; // Return completed HTML string
}

function toggleHowItWorks() {
    const content = document.getElementById("howItWorksContent");
    const toggle = document.querySelector(".collapse-toggle");

    content.classList.toggle("collapsed");
    toggle.classList.toggle("collapsed");
}

function loadDashboard() {
    // Get the stored analysis data from browser storage
    const storedData = localStorage.getItem("analysisData");
    
    if (storedData) { 
        const data = JSON.parse(storedData); // Converts the stored text back into usable JavaScript data
        
        // Create dashboard HTML structure with all analysis information
        document.getElementById("dashboard-container").innerHTML = ` 
            <div class="dashboard">
                <div class="dashboard-header">
                    <h2 class="dashboard-title">Literary Analysis Dashboard</h2>
                    <p class="dashboard-subtitle">Comprehensive insights from your text analysis</p>
                    
                    <div class="chart-selector">
                        <label for="chartDropdown">Select Chart Type:</label>
                        <select id="chartDropdown" onchange="switchChart()">
                            <option value="sentiment">Overall Sentiment Distribution</option> 
                            <option value="characters">Character Frequency</option>
                            <option value="character-sentiment">Character Sentiment Analysis</option>
                            <option value="colours">Colour Counter</option>
                        </select>
                    </div>
                </div>
                
                <!-- Interactive charts section -->
                <div class="single-chart-container">
                    <canvas id="dynamicChart"></canvas>
                </div>

                <!-- ALL ANALYSIS INFORMATION DISPLAYED BELOW CHARTS -->
                <div class="analysis-details">
                    
                    <!-- Basic text information section -->
                    <div class="analysis-section">
                        <h3>Text Overview</h3>
                        <div class="info-grid">
                            <div class="info-item">
                                <strong>Word Count:</strong> ${data.word_count}
                            </div>
                            <div class="info-item">
                                <strong>Overall Sentiment:</strong> ${data.overall_sentiment.compound.toFixed(3)} 
                                ${data.overall_sentiment.compound > 0.1 ? '(Positive)' : data.overall_sentiment.compound < -0.1 ? '(Negative)' : '(Neutral)'}
                            </div>
                            <div class="info-item">
                                <strong>Reading Level:</strong> ${data.reading_level ? data.reading_level.complexity : 'Unknown'}
                            </div>
                        </div>
                    </div>

                    <!-- Characters found by spaCy NER analysis -->
                    <div class="analysis-section">
                        <h3>Characters Detected</h3>
                        <div class="character-list">
                            ${Object.entries(data.character_count || {}).map(([name, count]) => 
                                `<div class="character-item"><strong>${name}:</strong> ${count} mentions</div>`
                            ).join('')}
                        </div>
                    </div>

                    <!-- Literary themes found by Word2Vec expansion -->
                    <div class="analysis-section">
                        <h3>Literary Themes</h3>
                        <div class="theme-grid">
                            ${Object.entries(data.literary_themes || {}).map(([theme, count]) => 
                                `<div class="theme-item">
                                    <span class="theme-name">${theme}</span>
                                    <span class="theme-count">${count}</span>
                                </div>`
                            ).join('')}
                        </div>
                    </div>

                    <!-- Word Cloud Section -->
                    <div class="analysis-section">
                        <h3>Word Cloud</h3>
                        <p>Most frequently mentioned words from characters and themes</p>
                        <div id="wordCloudContainer" style="text-align: center; min-height: 400px; border: 1px solid #ddd; border-radius: 8px; padding: 1rem;"></div>
                    </div>

                    <!-- Emotion analysis results if available -->
                    ${data.emotion_analysis ? `
                    <div class="analysis-section">
                        <h3>Emotion Analysis</h3>
                        <div class="theme-grid">
                            ${Object.entries(data.emotion_analysis).map(([emotion, count]) => 
                                `<div class="theme-item">
                                    <span class="theme-name">${emotion}</span>
                                    <span class="theme-count">${count}</span>
                                </div>`
                            ).join('')}
                        </div>
                    </div>
                    ` : ''}

                    <!-- Colour Count analysis if available -->
                    ${data.colour_symbolism ? `
                    <div class="analysis-section">
                        <h3>Colour Count</h3>
                        <div class="theme-grid">
                            ${Object.entries(data.colour_symbolism).map(([color, count]) => 
                                `<div class="theme-item">
                                    <span class="theme-name">${color}</span>
                                    <span class="theme-count">${count}</span>
                                </div>`
                            ).join('')}
                        </div>
                    </div>
                    ` : ''}

                    <div id="networkChart" style="width: 100%; height: 400px; border: 1px solid #ddd;"></div>

                    <!-- Author emotion palette with save functionality -->
                    ${data.emotion_palette ? `
                    <div class="analysis-section">
                        <h3>Author Emotion Palette</h3>
                        <div class="palette-preview">
                            <p><strong>Dominant Emotion:</strong> ${data.emotion_palette.dominant_emotion}</p>
                            <!-- Display the actual colour squares from the emotion analysis -->
                            <div class="palette-colors">
                                ${data.emotion_palette.palette.slice(0, 8).map(color => 
                                    `<div class="palette-color" style="background-color: ${color};" title="${color}"></div>`
                                ).join('')}
                            </div>
                            <!-- Action buttons for saving and viewing palettes -->
                            <div class="palette-actions">
                                <button onclick="savePaletteFromDashboard()" class="save-btn">Save Palette</button>
                                <a href="palettes.html" target="_blank" class="view-btn">View Gallery</a>
                            </div>
                        </div>
                    </div>
                    ` : ''}

                </div>
            </div>
        `; // Remember must use back ticks for multi-line HTML strings

        // Initialise the interactive charts
        switchChart();

        // Create word cloud in separate section
        createDynamicWordCloud(data);

        // Debug - check if relationship data exists
        console.log("Relationship data:", data.character_relationships);

        // Create relationship bubble chart if we have relationship data
        if (data.character_relationships) {
            createNetworkGraph(data.character_relationships);  // Show character connections as interactive bubbles
        }
    
    // If no stored analysis data found (user came directly to dashboard without running analysis)
    } else {
        document.getElementById("dashboard-container").innerHTML = 
        "<p>No analysis data found. Please run an analysis first.</p>";
    }
}

function createDashboardCharts(data) {
    // Dashboard Pie Chart
    const pieCanvas = document.getElementById("dashboardSentimentPie");
    if (pieCanvas) {
        const pieDrawingTool = pieCanvas.getContext("2d");
    
    // Existing pie chart code but with pieDrawingTool
    // Calculate percentages for the pie chart
    const positivePercent = (data.overall_sentiment.pos * 100).toFixed(1); // Converts VADER decimal to percentage with 1 decimal place (e.g. 0.65 becomes 65.0).
    const negativePercent = (data.overall_sentiment.neg * 100).toFixed(1); // Converts negative sentiment decimal to percentage
    const neutralPercent = (data.overall_sentiment.neu * 100).toFixed(1); // Converts neutral sentiment from dec. to %

        // Create the pie chart
    new Chart(pieDrawingTool, {
        type: "pie", // Choose pie chart type

        data: {
            labels: ["Positive", "Negative", "Neutral"], // Pie slice labels
            datasets: [{
                label: "Sentiment Distribution",
                data: [positivePercent, negativePercent, neutralPercent], // Pie slice values
                backgroundColor: [
                    "#22c55e", // Green for positive
                    "#ef4444", // Red for negative  
                    "#94a3b8"  // Gray for neutral
                ],

                borderColor: [
                    "#16a34a", // Darker green border
                    "#dc2626", // Darker red border
                    "#64748b"  // Darker gray border
                ],
                borderWidth: 2

            }]
        },
        
        options: { // Configuration settings that control how the chart looks and behaves (like settings menu for the chart)
            responsive: true, // Makes chart automatically resize when browser window changes size (responsive design)
            plugins: { // Extra features/add-ons that enhance the basic chart functionality
                legend: { // The colour-coded key that shows what each slice represents
                    position: "bottom" // Legend at bottom
                },
                title: { // Main Chart Title
                    display: true, // Shows the chart title (set to false to hide it completely)
                    text: "Overall Text Sentiment Distribution" // The actual heading text that appears above the chart
                }
            }
        }

    });
    }

    
    // Dashboard Doughnut Chart  
    const doughnutCanvas = document.getElementById("dashboardCharacterDoughnut");
    if (doughnutCanvas) {
        const doughnutDrawingTool = doughnutCanvas.getContext("2d");
        // Existing doughnut chart code but with doughnutDrawingTool

        const characterNames = Object.keys(data.character_count);
        const characterCounts = Object.values(data.character_count);

        new Chart(doughnutDrawingTool, {
            type: "doughnut",
    
        data: {
            labels: characterNames,
            datasets: [{ 
                    data: characterCounts,
                    backgroundColor: ["#3b82f6", "#ef4444", "#10b981", "#f59e0b", "#8b5cf6"]
                }]
            },
            options: { // Configuration settings that control how the chart looks and behaves 
                responsive: true, // responsive to screen size
                plugins: { // Extra features/add-ons that enhance the basic chart functionality
                    title: { 
                        display: true, // Shows the chart title (set to false to hide it completely)
                        text: "Character Frequency Distribution"
                    }
                }
            }
    
        });
    }
    
    // Dashboard Bar Chart
    const barCanvas = document.getElementById("dashboardSentimentChart");
    if (barCanvas) {
        const barDrawingTool = barCanvas.getContext("2d");
    // Existing bar chart code but with barDrawingTool

    // Prepare data for the chart
    const characterNames = []; // Array to store character names
    const sentimentScores = []; // Array to store their sentiment scores

    // Fill the arrays with data
    for (let character in data.character_sentiments) {
        characterNames.push(character); // Add character name
        sentimentScores.push(data.character_sentiments[character]); // Add their sentiment score
    }
    
        // Create the actual bar chart
    new Chart(barDrawingTool, {
        type: "bar", // What kind of chart - we choose bar

        data: {
            labels: characterNames, // These become the labels along the bottom (x-axis) - like "Elizabeth", "Darcy"

            datasets: [{
                label: "Character Sentiment Score", // This appears in the legend/tooltip to explain what the bars represent
                data: sentimentScores, // The actual numbers that determine bar height - like [0.8, -0.3, 0.5]
                backgroundColor: "rgba(54, 162, 235, 0.6)", // Fill colour inside the bars (blue with 60% opacity)
                borderColor: "rgba(54, 162, 235, 1)", // Colour of the bar edges/outlines (solid blue)
                borderWidth: 1 // How thick the border around each bar is (1 pixel)
            }]
        },

        options: { // Configuration settings for how the chart looks and behaves
            scales: { // Controls the axes (x and y lines with numbers/labels)
                y: { // Settings for the vertical (y) axis that shows the sentiment values
                    beginAtZero: true, // Make sure the y-axis starts at 0, not at the lowest data value
                    min: -1, // Minimum value on y-axis (most negative sentiment)
                    max: 1   // Maximum value on y-axis (most positive sentiment)
                }
            }
        }
    });
    }
}

// Chart switching system: Allows users to select different chart types from dropdown and displays the chosen chart
// Destroys previous chart to prevent memory issues and canvas conflicts
let currentChart = null; // Stores reference to the currently displayed chart so we can destroy it when switching to a new one

function switchChart() {
    const dropdown = document.getElementById("chartDropdown"); // Gets the dropdown element from the HTML page
    const selectedChart = dropdown.value; // Gets the currently selected option value from the dropdown (e.g. "sentiment", "characters")
    
    // Destroy existing chart if it exists
    if (currentChart) { // Checks if there's already a chart displayed on the canvas
        currentChart.destroy(); // Removes the existing chart from memory and canvas to prevent overlapping charts
    }
    
    // Get stored data
    const storedData = localStorage.getItem("analysisData"); // Retrieves the saved analysis results from browser storage
    const data = JSON.parse(storedData); // Converts the stored text back into usable JavaScript data object
    
    // Create selected chart
    const canvas = document.getElementById("dynamicChart"); // Gets the canvas element where the new chart will be drawn
    const drawingTool = canvas.getContext("2d"); // Gets the 2D drawing context for creating charts on the canvas
    
    if (selectedChart === "sentiment") { // If user selected the sentiment pie chart option
        currentChart = createDynamicSentimentPie(drawingTool, data); // Creates sentiment pie chart and stores reference
    } else if (selectedChart === "characters") { // If user selected the character frequency option
        currentChart = createDynamicCharacterDoughnut(drawingTool, data); // Creates character doughnut chart and stores reference
    } else if (selectedChart === "character-sentiment") { // If user selected the character sentiment analysis option
        currentChart = createDynamicCharacterBar(drawingTool, data); // Creates character sentiment bar chart and stores reference
    } else if (selectedChart === "colours") {  
        currentChart = createDynamicColourBar(drawingTool, data);
    }
}

// Creates pie chart showing overall sentiment percentages (positive, negative, neutral)
function createDynamicSentimentPie(drawingTool, data) {
    const positivePercent = (data.overall_sentiment.pos * 100).toFixed(1);
    const negativePercent = (data.overall_sentiment.neg * 100).toFixed(1);
    const neutralPercent = (data.overall_sentiment.neu * 100).toFixed(1);
    
    return new Chart(drawingTool, {
        type: "pie",
        data: {
            labels: ["Positive", "Negative", "Neutral"],
            datasets: [{
                data: [positivePercent, negativePercent, neutralPercent],
                backgroundColor: ["#22c55e", "#ef4444", "#94a3b8"],
                borderColor: ["#16a34a", "#dc2626", "#64748b"],
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { position: "bottom" },
                title: { display: true, text: "Overall Text Sentiment Distribution" }
            }
        }
    });
}

function createDynamicCharacterDoughnut(drawingTool, data) {
    return new Chart(drawingTool, {
        type: "doughnut",
        data: {
            labels: Object.keys(data.character_count),
            datasets: [{
                data: Object.values(data.character_count),
                backgroundColor: ["#3b82f6", "#ef4444", "#10b981", "#f59e0b", "#8b5cf6"]
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { position: "bottom" },
                title: { display: true, text: "Character Frequency Distribution" }
            }
        }
    });
}

function createDynamicCharacterBar(drawingTool, data) {
    return new Chart(drawingTool, {
        type: "bar",
        data: {
            labels: Object.keys(data.character_sentiments),
            datasets: [{
                label: "Character Sentiment Score",
                data: Object.values(data.character_sentiments),
                backgroundColor: "rgba(54, 162, 235, 0.6)",
                borderColor: "rgba(54, 162, 235, 1)",
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: { y: { beginAtZero: true, min: -1, max: 1 } },
            plugins: { title: { display: true, text: "Character Sentiment Analysis" } }
        }
    });
}

// ============================================================================

// Helper function to assign colours to different relationship types
function getRelationshipColor(relationshipType) {
    console.log("Getting color for:", relationshipType); // temporary debug
    // Map specific relationships to colors
    const relationshipColors = {
        // Family relationships - Red
        "mother": '#e74c3c',
        "father": '#e74c3c', 
        "sister": '#e74c3c',
        "brother": '#e74c3c',
        "daughter": '#e74c3c',
        "son": '#e74c3c',
        "wife": '#e74c3c',
        "husband": '#e74c3c',
        "aunt": '#e74c3c',
        "uncle": '#e74c3c',
        "cousin": '#e74c3c',
        "grandmother": '#e74c3c',
        "grandfather": '#e74c3c',
        "family": '#e74c3c',
        
        // Romantic relationships - Pink
        "romantic": '#e91e63',
        "love": '#e91e63',
        "loved": '#e91e63',
        "marry": '#e91e63',
        "married": '#e91e63',
        "beloved": '#e91e63',
        "darling": '#e91e63',
        
        // Friendship - Green
        "friendship": '#2ecc71',
        "friend": '#2ecc71',
        "friends": '#2ecc71',
        "companion": '#2ecc71',
        "ally": '#2ecc71',
        
        // Conflict - Purple
        "antagonistic": '#9b59b6',
        "enemy": '#9b59b6',
        "rival": '#9b59b6',
        "hate": '#9b59b6',
        
        // Professional - Blue
        "professional": '#3498db',
        "employer": '#3498db',
        "employee": '#3498db',
        "boss": '#3498db',
        
        // Social - Orange
        "social": '#f39c12',
        "neighbour": '#f39c12',
        "neighbor": '#f39c12',
        "acquaintance": '#f39c12'
    };
    
    return relationshipColors[relationshipType.toLowerCase()] || '#95a5a6'; // Gray for unknown
}

// ============================================================================

function createNetworkGraph(relationshipData) {
    console.log("Raw relationship data:", relationshipData); // temporary debug
    // Create network data for vis.js
    let nodes = new Set(); // nodes will store all the unique character names (like "Elizabeth") - new Set() automatically prevents duplicates - if "Elizabeth" appears multiple times, it only keeps one copy.
    let edges = []; // edges will store all the connections between characters (like "Elizabeth connects to Darcy")

    // Remove duplicate relationships and extract characters
    const uniqueRelationships = []; 
    const seen = new Set();

    // Object.values(relationshipData).flat() - Takes all relationship data and flattens it into one big list
    Object.values(relationshipData).flat().forEach(rel => { // .forEach(rel => { - For each relationship in that list, do the following:
        const key1 = `${rel.character1}-${rel.character2}-${rel.type}`; // Creates two keys - "Elizabeth-Darcy-romantic" and "Darcy-Elizabeth-romantic"
        const key2 = `${rel.character2}-${rel.character1}-${rel.type}`;
        
        // Checks if its seen either version before - prevents "A→B" and "B→A" being treated as different relationships
        if (!seen.has(key1) && !seen.has(key2)) {
            seen.add(key1);
            uniqueRelationships.push(rel); // If it's genuinely new - add it to unique list and mark it as "seen"
        }
    });

    uniqueRelationships.forEach(rel => { // For each unique relationship:
        console.log("Processing relationship:", rel);
        nodes.add(rel.character1); // Add the first character to our character list
        nodes.add(rel.character2); 
        // Since nodes is a Set, duplicates are automatically ignored

        // Create an edge 
        edges.push({ 
            from: rel.character1, // The line starts from this character
            to: rel.character2, // The line goes to this character
            label: rel.type, // label that appears for the edge (e.g. "Romantic")
            color: {
            color: getRelationshipColor(rel.type), // Uses the colour function to pick the right colour - not working right now though
            highlight: getRelationshipColor(rel.type),  // Color when highlighted
            hover: getRelationshipColor(rel.type)  // Color when hovered
            }
        });
    });

    // Convert nodes to vis.js format
    // Array.from(nodes) - Converts the Set of character names into a regular array
    const nodeArray = Array.from(nodes).map(name => ({id: name, label: name})); // .map(name => ({id: name, label: name})) - Transforms each name into the format vis.js expects
    // E.g. :      Before: ["Elizabeth", "Darcy", "Wickham"]

                // After:  [
                    // {id: "Elizabeth", label: "Elizabeth"}, id - Unique identifier for internal tracking
                    // {id: "Darcy", label: "Darcy"}, label - What actually appears on screen
                    // {id: "Wickham", label: "Wickham"}]
    
    // Create network - packaging the data
    const data = {nodes: nodeArray, edges: edges}; // Creates the final data package that vis.js expects
    
    // Configuring the Network Appearance
    const options = { 
        physics: {
            enabled: true, // Turn on automatic positioning (like gravity and springs) - could just have this line, but overlaps and other issues occur... 
            stabilization: {iterations: 200}, // Try 200 times to find the best arrangement
            barnesHut: { // 
                gravitationalConstant: -3000, // How strongly nodes repel each other (negative = push apart)
                centralGravity: 0.05, // How much everything gets pulled toward the centre
                springLength: 250, // Ideal distance between connected nodes (in pixels)
                springConstant: 0.02, // How "springy" the connections are
                damping: 0.09 // How quickly movement slows down (prevents endless bouncing)
            }
        },

        // Node Styling
        nodes: {
            shape: "circle", // Characters appear as circles (could be box, ellipse, etc.)
            size: 40, 
            // How character names are displayed:
            font: {
                size: 14,
                color: "#333333",
                face: "arial"
            },
            borderWidth: 2, // border of circle
            margin: 15 // 15 pixels of space around each character name
        },
        // Edge Styling
        edges: {
    width: 2,
    smooth: {
        type: "dynamic" // Lines curve smoothly instead of being straight
    },
        font: {
            size: 10,
            color: "#333333",
            strokeWidth: 3,
            strokeColor: "white"
        }
    }
};
    // Create the actual network
    // document.getElementById("networkChart") - Find the HTML container where the network should appear
    // data - Use the prepared character and relationship data
    // options - apply all the  styling and physics settings
    // new vis.Network(...) - Create the actual interactive network
    new vis.Network(document.getElementById("networkChart"), data, options); // 
}





// Saves emotion palette from dashboard page to browser storage
function savePaletteFromDashboard() {
    const storedData = localStorage.getItem("analysisData"); // Get current analysis data from browser storage
    if (storedData) {
        const data = JSON.parse(storedData); // Convert stored text back to JavaScript object
        if (data.emotion_palette) {
            // Prompt for author name
            const authorName = prompt("Enter author name:", data.emotion_palette.author || "Unknown Author"); // Ask user to input author name with default fallback
            if (authorName) {
                data.emotion_palette.author = authorName; // Update palette with user-provided author name
                
                // Save using the same method as palette-display.js
                const palettes = JSON.parse(localStorage.getItem("authorPalettes") || "[]"); // Get existing saved palettes or empty array
                const newPalette = {
                    ...data.emotion_palette, // Copy all palette data
                    id: Date.now(), // Add unique ID using current timestamp
                    timestamp: new Date().toISOString() // Add creation timestamp for sorting
                };
                
                const existingIndex = palettes.findIndex(p => p.author === newPalette.author); // Check if author already has a saved palette
                if (existingIndex !== -1) {
                    palettes[existingIndex] = newPalette; // Update existing palette
                    alert("Palette updated successfully!");
                } else {
                    palettes.push(newPalette); // Add new palette to collection
                    alert("Palette saved successfully!");
                }
                
                localStorage.setItem("authorPalettes", JSON.stringify(palettes)); // Save updated palette collection to browser storage
            }
        } else {
            alert("No emotion palette found to save"); // Error message if no palette data exists
        }
    }
}

// Saves emotion palette from results page to browser storage
function savePaletteFromResults() {
    const storedData = localStorage.getItem("analysisData"); // Get current analysis data from browser storage
    if (storedData) {
        const data = JSON.parse(storedData); // Convert stored text back to JavaScript object
        if (data.emotion_palette) {
            const authorName = prompt("Enter author name:", data.emotion_palette.author || "Unknown Author"); // Ask user to input author name
            if (authorName) {
                data.emotion_palette.author = authorName; // Set author name for the palette
                
                const palettes = JSON.parse(localStorage.getItem("authorPalettes") || "[]"); // Get existing palette collection
                const newPalette = {
                    ...data.emotion_palette, // Copy all emotion palette data
                    id: Date.now(), // Generate unique identifier
                    timestamp: new Date().toISOString() // Record when palette was saved
                };
                
                const existingIndex = palettes.findIndex(p => p.author === newPalette.author); // Look for existing palette by this author
                if (existingIndex !== -1) {
                    palettes[existingIndex] = newPalette; // Replace existing palette
                } else {
                    palettes.push(newPalette); // Add as new palette
                }
                
                localStorage.setItem("authorPalettes", JSON.stringify(palettes)); // Persist palette collection to browser storage
                alert("Palette saved successfully!");
            }
        }
    }
}

// Updates the emotion palette display on the results page
function updateEmotionPalette(data) {
    if (data.emotion_palette) {
        // Update the dominant emotion text
        const dominantElement = document.getElementById('dominantEmotion'); // Find the dominant emotion display element
        if (dominantElement) {
            dominantElement.textContent = data.emotion_palette.dominant_emotion; // Set the text to show primary emotion
        }
        
        // Update the color swatches
        const colorsDiv = document.getElementById('paletteColors'); // Find the colour palette container
        if (colorsDiv && data.emotion_palette.palette) {
            colorsDiv.innerHTML = data.emotion_palette.palette.slice(0, 6).map(color => 
                // Create clickable colour squares showing first 6 colours from palette
                `<div style='width: 40px; height: 40px; background: ${color}; border-radius: 4px; border: 2px solid white; box-shadow: 0 1px 3px rgba(0,0,0,0.2); cursor: pointer;' title='${color}' onclick='copyColor("${color}")'></div>`
            ).join(''); // Combine all colour squares into single HTML string
        }
    }
}

// Copies colour hex code to clipboard when user clicks colour swatch
function copyColor(color) {
    if (navigator.clipboard) { // Check if modern clipboard API is available
        navigator.clipboard.writeText(color).then(() => {
            alert("Copied ${color} to clipboard!"); // Success message for modern browsers
        }).catch(() => {
            alert("Copy failed - browser not supported");
        });
    } else {
        alert("Copy not supported in this browser");
    }
}
