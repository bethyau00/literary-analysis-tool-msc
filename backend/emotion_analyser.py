# Emotion Analysis Module - Literary Emotion Detection & Colour Palette Generation
# Uses Word2Vec expansion for author-palettes

from nltk.tokenize import word_tokenize, sent_tokenize # Import text processing functions from NLTK library - word_tokenize = splits text into individual words intelligently, sent_tokenize = splits text into sentences.
from nltk.corpus import stopwords # Stopwords are words that appear everywhere but don't carry meaning for emotion analysis (e.g. "and")
import nltk
from emotion_themes import ALL_EMOTIONS, EMOTION_COLOURS # Import emotion database and colour mappings from the separate file
# ALL_EMOTIONS = dictionary of emotion categories with their seed words
# EMOTION_COLOURS = dictionary mapping each emotion to specific hex color codes

from theme_analyser import auto_expand_themes  # Reuse the Word2Vec expansion function

# Ensure NLTK data is available
try:
    # Try to find the sentence splitting tool 
    nltk.data.find("tokenizers/punkt_tab") 
except LookupError:
    # If the tool isn't installed, automatically download it
    nltk.download("punkt_tab")

try:
    # Try to find the stopwords list (common English words)
    nltk.data.find("corpora/stopwords")
except LookupError:
    # If the stopwords list isn't installed, automatically download it - downloads a curated list of English words like "the", "and", "but", etc.
    nltk.download("stopwords")

# Analyse emotions in literary text using Word2Vec expansion and...
# returns dictionary with emotion names ("Joy &... ") and occurrence counts
def analyse_emotions(text):
    
    # Use Word2Vec expansion to find emotion-related words in this specific text
    # Reuses the same intelligent expansion as theme analysis
    expanded_emotions = auto_expand_themes(text, ALL_EMOTIONS)
    # E.g. if text contains "affection", "devotion", "attachment" near "love" words,
    
    # Prepare text for analysis - same process as theme analysis
    words = word_tokenize(text.lower())  # Split text into words, make lowercase
    stop_words = set(stopwords.words("english"))  # Get common English words to ignore
    filtered_words = [word for word in words if word.isalpha() and word not in stop_words]
    # Keep only meaningful words (letters only, no stopwords)
    
    # Count how often each emotion appears in the text
    emotion_counts = {}
    
    for emotion_name, emotion_words in expanded_emotions.items():
        # Go through each emotion category and its expanded word list
        count = 0
        
        for word in filtered_words:
            # Count how many times any word from this emotion appears
            if word in emotion_words:
                count += 1
        
        # Only include emotions that actually appear in the text
        if count > 0:
            # Convert emotion name to readable format (melancholy_wistfulness → Melancholy & Wistfulness)
            readable_name = emotion_name.replace("_", " & ").title() # Create empty dictionary to store results like {"Melancholy & Wistfulness": 5, "Passionate & Desire": 8}
            emotion_counts[readable_name] = count # Store the final result in dictionary, e.g. emotion_counts["Melancholy & Wistfulness"] = 5
    
    return emotion_counts

# ===============================================================


# Generate colour palette based on emotional analysis of text
def generate_emotion_palette(text, author_name="Unknown Author"):
    
    # First, analyse what emotions are present in the text
    emotion_counts = analyse_emotions(text) # Call emotion detection function to get the emotional breakdown of the text
    # This returns something like {"Melancholy & Wistfulness": 5, "Passionate & Desire": 8}
    
    # Handle case where no emotions are detected - return a basic neutral result with grey color instead of crashing
    if not emotion_counts:
        return {
            "author": author_name, 
            "palette": ["#6b7280"],  # Neutral grey if no emotions found
            "emotions": {}, 
            "dominant_emotion": "Neutral"
        }
    
    # Calculate relative emotional intensity
    total_emotions = sum(emotion_counts.values())  # Total emotion word count
    # Example: if Melancholy=5, Passion=8, Joy=2, then total_emotions=15 - helps calculate what percentage each emotion represents

    palette_colors = []  # List to store the final colour palette - empty list that will collect color hex codes like ["#ff0000", "#00ff00", "#0000ff"]
    

    # Sort emotions by frequency (most dominant emotions first)
    sorted_emotions = sorted(emotion_counts.items(), key=lambda x: x[1], reverse=True)
    # Sort the emotions by their count (second item in each tuple (ordered immutable sequence of elements))
    # lambda x: x[1] means "sort by the second element" (the count, not the name) - remember x[0] would be the first item which would be the emotion name like "Happy" or "Angry"
    # reverse=True puts highest counts first
    # Result: [("Passionate & Desire", 8), ("Melancholy & Wistfulness", 5), ("Joy & Happiness", 2)]


    # Generate colours based on the top 5 most prominent emotions
    for emotion_name, count in sorted_emotions[:5]:

        # Convert readable name back to original format for colour lookup
        # "Melancholy & Wistfulness" → "melancholy_wistfulness"
        emotion_key = emotion_name.lower().replace(" & ", "_")
        
        # Check if colours defined for this emotion
        if emotion_key in EMOTION_COLOURS:
            # Calculate what percentage of total emotions this represents
            percentage = (count / total_emotions) * 100 # Example: if count=8 and total_emotions=15, then percentage = (8/15)*100 = 53.3%
            colors = EMOTION_COLOURS[emotion_key]  # Get the colour palette for this emotion
            
            # Add colours based on how dominant this emotion is
            if percentage > 20: # Very dominant emotion (>20% of all emotions)
                palette_colors.extend(colors[:3]) # Add 3 colours from this emotion

            elif percentage > 10: # Moderately strong emotion (10-20%)
                palette_colors.extend(colors[:2]) # Add 2 colours

            else: # Present but subtle emotion (5-10%)
                palette_colors.append(colors[0]) # Add 1 colour

            
    # Return the complete emotional profile and colour palette
    return {
        "author": author_name, 
        "palette": palette_colors[:8], # Limit to maximum 8 colours for clean display
        "emotions": emotion_counts, # All detected emotions and their counts
        "dominant_emotion": sorted_emotions[0][0] if sorted_emotions else "Neutral" # Most frequent emotion - sorted_emotions[0][0] gets the name of the most frequent emotion (first item, first part of tuple)
    }


# Compare emotional profiles between different authors
def compare_author_emotions(author_palettes):

    if len(author_palettes) < 2: # len() counts how many items are in the list
        return "Need at least 2 authors to compare"
    
    comparison = {} # Empty dictionary to store comparison results for each author
    
    # Loop through each author's emotional palette data
    for palette in author_palettes: 
        # Extract key information from each author's palette
        author = palette["author"]
        dominant = palette["dominant_emotion"]
        emotion_count = len(palette["emotions"])
        
        # Create a summary profile for this author showing their emotional characteristics
        comparison[author] = {
            "dominant_emotion": dominant, # What emotion this author uses most (e.g. "Melancholy")
            "emotional_range": emotion_count, # How many different emotions they show (emotional complexity)
            "palette_richness": len(palette["palette"]) # How many colours in their palette (visual complexity)
        }
    
    return comparison # Return comparison data showing each author's emotional characteristics


# Get a simple emotional summary of the text - returns the top 3 emotions and overall emotional tone
def get_emotion_summary(text):

    # Get the full emotional analysis of the text
    emotion_counts = analyse_emotions(text)
    
    # Handle case where no emotions are found (return simple message)
    if not emotion_counts:
        return "Emotionally neutral text - no strong emotional patterns detected"
    
    # Get top 3 emotions - sort emotions by frequency and take top 3 most prominent ones
    # Same sorting logic as before, but limited to 3 results for summary (see above)
    top_emotions = sorted(emotion_counts.items(), key=lambda x: x[1], reverse=True)[:3]

    # Determine overall tone based on dominant emotion categories
    dominant_emotion = top_emotions[0][0].lower()
    # Get the most frequent emotion and make it lowercase for comparison

    if any(word in dominant_emotion for word in ["joy", "happiness", "serenity", "triumph"]):
        tone = "Positive"
    # Check if any positive emotion words appear in the dominant emotion name
    # any() returns True if at least one condition is met
    
    elif any(word in dominant_emotion for word in ["sadness", "sorrow", "despair", "melancholy"]):
        tone = "Melancholic"
    # Check for sad emotions in the dominant emotion

    elif any(word in dominant_emotion for word in ["anger", "rage", "hatred"]):
        tone = "Intense/Dark"

    elif any(word in dominant_emotion for word in ["fear", "horror", "terror"]):
        tone = "Gothic/Fearful"

    elif any(word in dominant_emotion for word in ["love", "passion", "romantic"]):
        tone = "Romantic"

    else:
        tone = "Complex/Mixed"
    # If dominant emotion doesn't fit clear categories, call it complex

    summary = f"Overall tone: {tone}\n"
    # Create first line of summary using f-string formatting
    summary += f"Top emotions: {', '.join([emotion for emotion, count in top_emotions])}"
    # Add second line showing the top 3 emotions
    
    return summary # Return the complete emotional summary as a formatted string