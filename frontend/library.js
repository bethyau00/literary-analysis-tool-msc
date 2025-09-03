// Just book selection

// Creates and displays all the book cards on the webpage
function renderBooks() {
    const grid = document.getElementById("booksGrid"); // Find the empty container where books will go

    // Loop through every book in our library and create HTML for each one
    // .map() takes each book and transforms it into HTML, then .join('') sticks them all together
    grid.innerHTML = sampleLibrary.map(book => `
        <div class="book-card" onclick="selectBook(${book.id})" data-book-id="${book.id}">
            <!-- The clickable book card that calls selectBook() when clicked -->
            
            <div class="book-cover">
                <img src="${book.cover}" alt="${book.title} cover" 
                    style="width: 100%; height: 100%; object-fit: cover; border-radius: 12px;">
            </div
            
            <div class="book-info">
                <!-- The information section below the cover -->
                <h3>${book.title}</h3> <!-- Book title as a heading -->
                <div class="book-author">by ${book.author}</div> <!-- Author name -->
                <div class="book-meta">
                    <!-- Small badges showing publication year -->
                    <span class="year-badge">${book.year}</span> <!-- Coloured badge for year like "1897" -->
                </div>
            </div>
        </div>
    `).join(''); // .join('') combines all the individual book HTML into one big string
}

/**
 * This function runs when someone clicks on a book card
 * It copies the book's text into the main textarea so they can analyse it
 * @param {number} bookId - The unique number that identifies which book was clicked
 */
function selectBook(bookId) {
    // Search through the book collection to find the one that matches the clicked ID
    const book = sampleLibrary.find(b => b.id === bookId);
    
    // Safety check - make sure we actually found the book...
    if (!book) {
        console.error("Book not found:", bookId); // Tell dev  if something went wrong
        return; // Stop the function if book cannot be found.
    }

    // Find the big text box where users type or paste text
    const textInput = document.getElementById("textInput");
    if (!textInput) {
        console.error("Text input element not found"); // Tell dev if text box is missing
        return; // Stop if if text box can't be found
    }

    // Put the book's excerpt text into the text box (this replaces whatever was there before)
    textInput.value = book.excerpt;
    
    // Smoothly scroll the page so the text box is visible in the middle of the screen
    textInput.scrollIntoView({
        behavior: "smooth", // Makes it scroll smoothly instead of jumping instantly
        block: "center" // Positions the text box in the centre of the screen
    });
    
    // Give visual feedback by changing the text box colours to show something happened
    textInput.style.borderColor = "#10b981"; // Change border to green
    textInput.style.backgroundColor = "#ecfdf5"; // Change background to light green
    
    // After 2 seconds, change the colours back to normal
    setTimeout(() => {
        textInput.style.borderColor = "#e2e8f0"; // Back to original grey border
        textInput.style.backgroundColor = ""; // Back to original white background
    }, 2000); // 2000 milliseconds = 2 seconds

    // Show a little popup message to confirm what just happened
    showNotification(`"${book.title}" by ${book.author} has been loaded into the text area.`);
}

/**
 * Creates and shows a small popup notification in the corner
 * Tell user like "Book loaded successfully"
 * @param {string} message - The text to display in the popup
 */
function showNotification(message) {
    // Create a new HTML element to hold our notification message
    const notification = document.createElement("div");
    notification.textContent = message; // Put the message text inside the element
    notification.className = "notification"; // Use CSS class 

    // Add the notification to the webpage
    document.body.appendChild(notification);

    // After a tiny delay, make the notification slide in and become visible
    setTimeout(() => {
        notification.style.opacity = "1"; // Fade in to fully visible
        notification.style.transform = "translateX(0)"; // Slide to its final position
    }, 100); // Wait 100 milliseconds before starting the animation

    // After 3 seconds, start hiding the notification
    setTimeout(() => {
        notification.style.opacity = "0";// Fade out
        notification.style.transform = "translateX(100px)"; // Slide back off-screen
        
        // After the fade-out animation finishes, completely remove it from the webpage
        setTimeout(() => {
            if (notification.parentNode) { // Check it's still attached to the page
                notification.parentNode.removeChild(notification); // Remove it completely
            }
        }, 300); // Wait 300ms for the animation to finish
    }, 3000); // Show for 3000 milliseconds = 3 seconds
}

//Sets up the book library when the webpage first loads
function initializeLibrary() {
    // Create and display all the book cards
    renderBooks();

    // Log a message to help developers know everything worked
    console.log("Library initialised with", sampleLibrary.length, "books");
}

// Wait for the webpage to fully load, then set up the library
document.addEventListener("DOMContentLoaded", function() {
    // Check if the book grid container actually exists on the page before trying to use it
    if (document.getElementById('booksGrid')) {
        initializeLibrary(); // Start setting up the library
    }
    // If the container doesn't exist, just do nothing (probably means we're on a different page)
});