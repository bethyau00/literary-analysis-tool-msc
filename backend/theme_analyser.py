# Theme Analyser - Automatic Literary Theme Detection (better than YAKE!)
# Uses Word2Vec to intelligently expand theme word lists based on the specific text being analysed
from gensim.models import Word2Vec
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
import nltk

# Automatic setup for NLTK language processing tools - checks if required language tools are installed, and downloads them if missing
# The download only happens the first time - after that it just checks they exist
try:
    nltk.data.find("tokenizers/punkt_tab") # Look for the sentence splitter tool
except LookupError: # If the sentence splitter tool is missing...
    nltk.download("punkt_tab") # Download it automatically (happens once only)

try:
    nltk.data.find("corpora/stopwords") # Look for the list of common English words
except LookupError: # If the common words list is missing...
    nltk.download("stopwords") # Download it automatically (happens once only)


# Starting theme categories with a few 'seed' words each (changed now - to separating files)
# These will be automatically expanded based on the text content 
from theme_seeds import SEED_THEMES # Import theme definitions from separate file for easy updating

# Function to automatically expand theme word lists using Word2Vec
def auto_expand_themes(text, seed_themes):
    # Uses ML to find words similar to the seed themes within the specific text parsed. 
    # E.g. Pride and Prejudice - "love" might expand to include "affection", "attachment" and marriage"

    # Prepare the text for Word2Vec training
    sentences = sent_tokenize(text.lower()) # Split text into individual sentences to allow comp to read text
    tokenized_sentences = [] # Empty list to store word lists for each sentence - tokenized with a "z" is less confusing cause NLTK function names are American Spelling - note some issues becauss remembeer you used colour initially (note where you used color and colour)
    
    # Convert each sentence into a list of words
    for sentence in sentences:
        words = word_tokenize(sentence)  # Split sentence into individual words
        # Filter out punctuation and very short words (see comment on isalpha and length of word)
        clean_words = [word for word in words if word.isalpha() and len(word) > 2] # Keeps letter words like "love", rejects "!" or "an" - needs to be more than 2 letters
        if len(clean_words) > 3: # Only keep sentences with enough words for CONTEXT! - sentences must have more than 3 words - 3 words is not enough for CONTEXT!
            tokenized_sentences.append(clean_words) # Append to empty list (see tokinised_sentences)
    
    # Check if we have enough text to train Word2Vec
    if len(tokenized_sentences) < 10:  # Not enough text for meaningful results
        return seed_themes  # Return original seed themes without expansion
    
    # Train Word2Vec model on this specific text - ML 
    # This learns which words appear in similar contexts
    try:
        model = Word2Vec( # Attempt to train the AI model - if it works fine continue to code (the theme expansion):
            sentences=tokenized_sentences, # Give the AI all the clean sentences to learn from
        
            vector_size=100, # Use 100 memory slots to remember details about each word
            window=5, # Look at 5 words before and 5 words after each word to understand context
            min_count=2, # Only include words that appear at least twice
            workers=1 # Use single thread for consistency
        )
        
        expanded_themes = {}  # Dictionary to store expanded theme word lists. 
        
        # Expand each theme by finding similar words
        for theme_name, seed_words in seed_themes.items(): # Loop through each theme category (love_romance, death_mortality, etc.)
            theme_words = set(seed_words)  # Start with original seed words (start with our basic theme words before adding AI-found words) - set() = creates a collection that automatically removes duplicates 
            
            # For each seed word, find similar words in this text
            for seed_word in seed_words: # Go through each starter word in this theme one by one (e.g. for love theme, check "love", then "heart", then "romance", etc.)
                if seed_word in model.wv:  # Check if word appears in our trained model - model.wv = Word2Vec's word vectors (AI's learned word relationships)
                    # only proceed if the AI actually learned about this word from the text

                    # Find words most similar to this seed word
                    similar_words = model.wv.most_similar(seed_word, topn=5) # most_similar() = AI function that finds words used in similar contexts
                    # topn=5 = get the 5 most similar words to this seed word
                    
                    # Add words that are highly similar (similarity > 0.6)
                    for similar_word, similarity in similar_words:
                        if similarity > 0.6:  # Only add very similar words... 0.6 = 60% similarity threshold (prevents adding random words)
                            theme_words.add(similar_word) # puts the new word into theme's word collection / set (see above) automatically prevents duplicate words
            
            expanded_themes[theme_name] = list(theme_words)
            # Stored example: expanded_themes["love_romance"] = ["love", "heart", "romance", "affection", "marriage"]

        return expanded_themes # Send back all themes with their expanded word lists
        
    except Exception as e:  # If Word2Vec training fails 
        print(f"Word2Vec training failed: {e}")
        return seed_themes  # Fall back to original seed themes (if AI fails, just use the basic theme words without expansion)

# Function to count how often each theme appears in the text
def analyse_literary_themes(text):
    # Analyses a literary text to find and count major themes.
    # Returns a dictionary with theme names and how often they appear.
    
    # This makes "love" theme smarter by adding words like "affection", "marriage" that appear near "love" in THIS text
    expanded_themes = auto_expand_themes(text, SEED_THEMES) # auto_expand_themes - function above = AI function that finds similar words using Word2Vec machine learning
    
    # Prepare text for analysis
    # word_tokenize() = NLTK function that intelligently splits text into individual words
    # Result: "Elizabeth loved Darcy." becomes ["elizabeth", "loved", "darcy", "."]
    words = word_tokenize(text.lower()) 
    
    # Remove common English words that don't carry thematic meaning
    stop_words = set(stopwords.words("english"))
    filtered_words = [word for word in words if word.isalpha() and word not in stop_words] # Keeps only meaningful words like "love", "death", "marriage", "elizabeth"
    
    # Count how many times each theme appears
    theme_counts = {} 
    
    # Loop through each theme category from our expanded list
    for theme_name, theme_words in expanded_themes.items():
        count = 0  # Counter for this theme
        
        # Count how many times any word from this theme appears
        for word in filtered_words: # Go through every meaningful word in the text one by one
            if word in theme_words: # Check if this word belongs to our current theme's word list (e.g. if word="love" and we're checking love_romance theme, this is True)
                count += 1 # So add 1 to counter.
        
        # Only include themes that actually appear in the text
        if count > 0: # Ignore themes with 0 matches
            # Convert theme name to readable format
            readable_name = theme_name.replace("_", " & ").title()
            theme_counts[readable_name] = count 
    
    return theme_counts 

# Function to get simple theme analysis without Word2Vec (backup method) - uses only the seed words if Word2Vec fails or text is too short
def get_basic_themes(text):
    # Simple theme detection using only seed words.
    # Used as backup if Word2Vec expansion fails.

    # Split the text into individual words and make everything lowercase (so "Love" and "love" are treated the same)
    words = word_tokenize(text.lower())

    # Get a list of common English words like "the", "and", "is" that we want to ignore
    stop_words = set(stopwords.words("english"))
    filtered_words = [word for word in words if word.isalpha() and word not in stop_words] 
    
    theme_counts = {} # Create an empty container to store our theme results (like "Love & Romance: 5") - this time for the backup... 
    
    for theme_name, seed_words in SEED_THEMES.items(): # Go through each theme category one by one (love, death, power, etc.)
        count = sum(filtered_words.count(word) for word in seed_words) # Count how many times ANY of this theme's seed words appear in the text
        if count > 0: # Only include themes that actually appear in the text (ignore themes with zero occurrences)
            readable_name = theme_name.replace("_", " & ").title() # Convert "love_romance" into "Love & Romance" for nice display
            theme_counts[readable_name] = count  # Store the result like "Love & Romance: 5" in our results container
    
    return theme_counts # Send back all the theme counts we found





from theme_seeds import SEED_THEMES

# Simple colour word counting - just counts how often each colour appears
def count_color(text):
    words = word_tokenize(text.lower())
    stop_words = set(stopwords.words("english"))
    filtered_words = [word for word in words if word.isalpha() and word not in stop_words]
    
    # Basic colour words only - no symbolism, just counting
    basic_colours = {
        "red": ["red", "crimson", "scarlet", "ruby", "cherry", "burgundy"],
        "blue": ["blue", "azure", "navy", "cobalt", "sapphire", "turquoise"],
        "green": ["green", "emerald", "jade", "olive", "lime", "forest"],
        "yellow": ["yellow", "gold", "golden", "amber", "lemon", "canary"],
        "purple": ["purple", "violet", "lavender", "plum", "mauve", "lilac"],
        "orange": ["orange", "tangerine", "peach", "coral", "apricot"],
        "pink": ["pink", "rose", "salmon", "fuchsia", "magenta"],
        "brown": ["brown", "bronze", "tan", "chestnut", "mahogany"],
        "black": ["black", "ebony", "charcoal", "obsidian", "jet"],
        "white": ["white", "ivory", "cream", "pearl", "snow", "silver"],
        "grey": ["grey", "gray", "ash", "slate", "pewter", "steel"]
    }
    
    colour_counts = {}
    
    for colour_name, colour_words in basic_colours.items():
        count = sum(filtered_words.count(word) for word in colour_words)
        if count > 0:
            colour_counts[colour_name] = count
    
    return colour_counts
