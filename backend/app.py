from flask import Flask
from flask import request # Gets data from frontend
from flask import jsonify # sends data to frontend
from flask_cors import CORS
import spacy # Import the spaCy library for natural language processing (NLP)
from collections import Counter # For counting how often each character appears
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer # Analyses if text is positive, negative or neutral
import yake  # Library for automatic keyword extraction to find themes
import textstat  # Library for text complexity and readability analysis
import nltk
from theme_analyser import analyse_literary_themes # Import the theme detection function
from theme_analyser import count_color # Import the colour symbolism function
from emotion_analyser import analyse_emotions, generate_emotion_palette 

from nltk.collocations import BigramCollocationFinder  # Finds meaningful word pairs in text
from nltk.metrics import BigramAssocMeasures  # Measures how strongly word pairs are connected
from nltk.tokenize import word_tokenize  # Splits text into individual words more accurately than basic split()

nltk.download('punkt')
nltk.download('stopwords')

nlp = spacy.load("en_core_web_sm") # Load English language model for entity recognition (e.g. e.g. "Elizabeth Bennet", "Mr. Darcy")
nlp.max_length = 2000000 # Allow processing of very long texts (up to 2 million characters)
analyser = SentimentIntensityAnalyzer() # Create sentiment analyser to measure positive/negative emotions in text

literary_app = Flask(__name__) # Create the Flask application/create web application
CORS(literary_app)  # Allow frontend to communicate with backend 

@literary_app.route("/") # When someone visits the main page...
def home(): # Run this function
    return "Literary Analysis API - Ready" # Show this message

@literary_app.route("/analyse", methods=["POST"]) # When the frontend sends text for analysis

# Main analysis function: Flask API endpoint that processes literary text and returns NLP analysis results as JSON
def analyse_text():
    data = request.get_json() # Get the data sent from the front in w/ in-built method
    if "text" in data: 
        text = data["text"] # Use the text they sent
    else: 
        text = "" # Use empty string if they didn't send text

    # Stick to super basic analysis for now
    word_count = len(text.split()) # Count how many words there are
    analysis_data = extract_characters_and_sentiment(text) # Run all our NLP analysis on the text (e.g. find characters, sentiment, etc.)
    return jsonify({ # Send all results back to frontend as JSON data
        "word_count": word_count, # Total word count
        "character_count": analysis_data["character_count"], # How often each character appears
        "relationship_count": analysis_data["relationship_count"], # Which characters appear together
        "overall_sentiment": analysis_data["overall_sentiment"], # Positive/negative score for whole text
        "character_sentiments": analysis_data["character_sentiments"], # Sentiment score for each character
        "themes": analysis_data["themes"], # Important keywords/themes found by YAKE
        "literary_themes": analysis_data["literary_themes"], # Send theme analysis results (Love & Romance: 23, Death & Mortality: 8, etc.) to frontend
        "reading_level": analysis_data["reading_level"],
        "colour_symbolism": analysis_data["colour_symbolism"],
        "emotion_analysis": analysis_data["emotion_analysis"],
        "emotion_palette": analysis_data["emotion_palette"],  
        "character_relationships": analysis_data["character_relationships"],
        "message": "Your analysis is complete." # Status message for user
    })


# Detect different types of relationships between characters in literary text. 
# Returns categorised relationships like family, romantic, friendship, etc. 
def analyse_relationships(text, character_names):
    
    relationships = {
        "family": [],           # Empty list to store family relationships (parents, siblings, etc.)
        "romantic": [],         # Empty list to store love relationships (couples, marriages, etc.)
        "friendship": [],       # Empty list to store friendship connections (mates, companions, etc.)
        "antagonistic": [],     # Empty list to store conflict relationships (enemies, rivals, etc.)
        "professional": [],     # Empty list to store work relationships (boss-employee, etc.)
        "social": []           # Empty list to store general social connections (neighbours, acquaintances, etc.)
        }
   
    # Use SpaCy to parse the text properly - this analyses grammar structure instead of just looking for words
    doc = nlp(text)  # SpaCy breaks down the text into sentences, words, and understands grammar relationships
   
    # Simple relationship indicators - key words that indicate different relationship types
    family_words = {"mother", "father", "sister", "brother", "daughter", "son", "wife", "husband", "aunt", "uncle", "cousin", "grandmother", "grandfather"}  # Set of family relationship words (using curly braces makes a "set" - faster for checking if word exists)
    romantic_words = {"love", "loved", "marry", "married", "kiss", "kissed", "romance", "romantic", "beloved", "darling"}  
    friendship_words = {"friend", "friends", "friendship", "companion", "ally", "mate", "pal", "buddy"}  
    antagonistic_words = {"enemy", "enemies", "rival", "hate", "hated", "fight", "fought", "betray", "betrayed"}  
    professional_words = {"employer", "employee", "boss", "servant", "master", "colleague", "client", "doctor", "teacher"}  
    social_words = {"neighbour", "neighbor", "acquaintance", "guest", "visitor", "stranger"} 
    
    # Check each sentence using SpaCy's sentence detection - SpaCy properly splits text into grammatical sentences
    for sent in doc.sents:  # Loop through each sentence that SpaCy identified (much better than splitting on full stops)
        # Find characters in this sentence - look for person names that already identified as main characters
        chars_in_sent = [] 
        for ent in sent.ents:  # Loop through all entities (people, places, organisations) that SpaCy found in this sentence
            if ent.label_ == "PERSON" and ent.text in character_names:  # Check if this entity is a person AND is one of the main characters
                chars_in_sent.append(ent.text)  # Add this character name to our list for this sentence
        
        # Only analyse if we have 2+ characters - need at least two people to have a relationship
        if len(chars_in_sent) >= 2:  
            # Use dependency parsing to understand relationships - SpaCy understands grammar structure, not just word proximity
            for token in sent: 
                if token.lemma_.lower() in family_words:  # Check if this word is a family relationship word (.lemma_ gives root form: "loved" becomes "love")

                    # Check if this word grammatically connects characters - dependency parsing shows how words relate grammatically
                    if token.dep_ in ["attr", "nsubj", "dobj", "pobj"] and len(chars_in_sent) == 2:  # token.dep_ shows grammatical role: "attr"=attribute, "nsubj"=subject, "dobj"=direct object, "pobj"=object of preposition
                        rel = {  # Create relationship dictionary with all the details
                            "character1": chars_in_sent[0], 
                            "character2": chars_in_sent[1], 
                            "type": token.lemma_.lower(),  # The relationship type (e.g. "mother", "sister")
                            "evidence": sent.text[:100] + "..."  # First 100 characters of the sentence as proof this relationship exists
                        }
                        if rel not in relationships["family"]:  # Check if we've already recorded this exact relationship
                            relationships["family"].append(rel)  # Add this family relationship to our family list
                
                elif token.lemma_.lower() in romantic_words:  # Check if this word indicates romance/love
                    if token.dep_ in ["attr", "nsubj", "dobj", "pobj"] and len(chars_in_sent) == 2:  # Same grammar check as above
                        rel = {  # Create romantic relationship record
                            "character1": chars_in_sent[0],  
                            "character2": chars_in_sent[1],  
                            "type": "romantic",  # Label as romantic relationship
                            "evidence": sent.text[:100] + "..."  # Store evidence text
                        }
                        if rel not in relationships["romantic"]:  # Avoid duplicate romantic relationships
                            relationships["romantic"].append(rel)  # Add to romantic relationships list
                
                elif token.lemma_.lower() in friendship_words:  # Check if this word shows friendship
                    if token.dep_ in ["attr", "nsubj", "dobj", "pobj"] and len(chars_in_sent) == 2:  # Grammar check ensures word actually describes relationship between characters
                        rel = {  # Create friendship relationship record
                            "character1": chars_in_sent[0],  
                            "character2": chars_in_sent[1],  
                            "type": "friendship",  # Label as friendship
                            "evidence": sent.text[:100] + "..."  # Evidence sentence
                        }
                        if rel not in relationships["friendship"]:  # Prevent duplicate friendships
                            relationships["friendship"].append(rel)  # Add to friendship list
                            
                elif token.lemma_.lower() in antagonistic_words:  # Check if this word shows conflict/hostility
                    if token.dep_ in ["attr", "nsubj", "dobj", "pobj"] and len(chars_in_sent) == 2:  # Grammar check for actual relationship
                        rel = {  # Create antagonistic relationship record
                            "character1": chars_in_sent[0],  
                            "character2": chars_in_sent[1],  
                            "type": "antagonistic",  # Label as conflict/enemy relationship
                            "evidence": sent.text[:100] + "..."  # Evidence text
                        }
                        if rel not in relationships["antagonistic"]:  # Avoid duplicate conflicts
                            relationships["antagonistic"].append(rel)  # Add to antagonistic relationships
                            
                elif token.lemma_.lower() in professional_words:  # Check if this word indicates work/business relationship
                    if token.dep_ in ["attr", "nsubj", "dobj", "pobj"] and len(chars_in_sent) == 2:  # Grammar validation
                        rel = {  # Create professional relationship record
                            "character1": chars_in_sent[0], 
                            "character2": chars_in_sent[1],  
                            "type": "professional",  # Label as work relationship
                            "evidence": sent.text[:100] + "..."  # Evidence sentence
                        }
                        if rel not in relationships["professional"]:  # No duplicate work relationships
                            relationships["professional"].append(rel)  # Add to professional list
                            
                elif token.lemma_.lower() in social_words:  # Check if this word shows general social connection
                    if token.dep_ in ["attr", "nsubj", "dobj", "pobj"] and len(chars_in_sent) == 2:  # Grammar check
                        rel = {  # Create social relationship record
                            "character1": chars_in_sent[0],  
                            "character2": chars_in_sent[1],  
                            "type": "social",  # Label as social connection
                            "evidence": sent.text[:100] + "..."  # Evidence text - not used atm
                        }
                        if rel not in relationships["social"]:  # Prevent duplicate social connections
                            relationships["social"].append(rel)  # Add to social relationships list
    
    return relationships  # Send back all the relationships we found, properly categorised
        
    






    

# Function to find character names in any text
def extract_characters_and_sentiment(text):
    # Analyse overall sentiment of the text
    overall_sentiment = analyser.polarity_scores(text)

    # Analyse themes and keywords in the text
    kw_extractor = yake.KeywordExtractor()
    keywords = kw_extractor.extract_keywords(text)

    # Analyse literary themes using Word2Vec expansion
    theme_analysis = analyse_literary_themes(text)

    # Run colour symbolism analysis on the text to find colour-related themes
    # Looks for colour words like "red", "crimson", "blood" and counts how often they appear
    # Returns dictionary like {"Red & Passion": 8, "White & Purity": 3}
    # Stores results in colour_analysis variable to send to frontend
    colour_analysis = count_color(text)

    emotion_analysis = analyse_emotions(text)
    emotion_palette = generate_emotion_palette(text, "Unknown Author")

    # Format keywords for frontend (top 10 most important themes)
    theme_list = []
    for item in keywords[:10]:  # Take top 10 keywords
        keyword = item[0]  # First item is the keyword text
        score = float(item[1])  # Second item is the score (convert numpy float to regular float)
        theme_list.append({
            "theme": keyword,  # The actual keyword/theme text
            "importance": round(1 - score, 3)  # Convert YAKE score to importance
    })

    character_sentiments = {} # Empty dictionary to store sentiment scores for each character

    analysis_result = nlp(text) # Analyse the text using spaCy to understand its structure and entities 

    relationships = [] # Empty list to store character relationships

    # Print each sentence to see how spaCy breaks up the text
    for sentence in analysis_result.sents: # Loop through each sentence spaCy identified
        print(sentence.text) # Display the text content of this sentence

        # Get sentiment for this specific sentence
        sentence_sentiment = analyser.polarity_scores(sentence.text)

        # Find which characters appear in this specific sentence
        sentence_characters = [] # Create empty list to collect characters found in this sentence
        for sentence_character in sentence.ents: # Loop through all entities spaCy found in this sentence
            if sentence_character.label_ == "PERSON": # Check if this entity is a person (not place/organisation)
                character_name = sentence_character.text # Display all characters found in this sentence - in the terminal
                sentence_characters.append(character_name)

                # Track sentiment for this character
                if character_name not in character_sentiments:
                    character_sentiments[character_name] = []
                character_sentiments[character_name].append(sentence_sentiment["compound"])

        print("Characters in this sentence:", sentence_characters) # Display all characters found in this sentence      

        if len(sentence_characters) >= 2: # If 2 or more characters appear in same sentence, they have a relationship
            for i in range(len(sentence_characters)): # Loop through each character
                for j in range(i+1, len(sentence_characters)): # Loop through remaining characters to avoid duplicates
                    relationships.append((sentence_characters[i], sentence_characters[j])) # Store character pair as relationship


    # Empty list to store character names we find
    potential_characters = []
            
    for character in analysis_result.ents: # Loop through all entities (.ents = short for entities - people, places, organisations found by spaCy)
        if character.label_ == "PERSON": # Check if this entity is labeled as a person (not a place or organisation)
            name = character.text.strip() # Clean up the name (remove extra spaces)
            
            # Clean possessive forms
            clean_name = name.replace("'s", "").replace("'s", "")

            if len(name) > 1 and name[0].isupper(): # Must be more than 1 letter and start with capital
                standalone_titles = ["miss", "mr", "mrs", "dr", "sir", "lady", "lord"]
                if clean_name.lower() not in standalone_titles:
                    potential_characters.append(clean_name) # Add the actual name text to our list

    # Clean names before counting to merge e.g. "Tom" and "Tom's"
    cleaned_characters = [name.replace("'s", "").replace("'s", "") for name in potential_characters]
    name_count = Counter(cleaned_characters) # Count how many times each character appears in the text

    # Context words that usually appear near real character names in literature
    literary_contexts = [
        # Possession/relationships - showing ownership or connection to characters
        ["'s", "his", "her", "their", "whose", "my", "your", "our", "mine", "yours", "hers", "theirs", "belonging", "owned", "possessed"],
        
        # Character descriptions - words that describe people in stories
        ["character", "protagonist", "hero", "heroine", "villain", "antagonist", "figure", "person", "individual", "soul", "being", "creature", "man", "woman", "boy", "girl", "child", "adult", "youth", "elder"],
        
        # What characters do mentally - thoughts and feelings (both British and American spelling)
        ["felt", "thought", "realised", "realized", "understood", "remembered", "wondered", "hoped", "feared", "believed", "doubted", "imagined", "dreamed", "worried", "considered", "pondered", "reflected", "contemplated", "mused", "brooded", "suspected", "knew", "forgot", "recognised", "recognized", "recalled"],
        
        # Physical descriptions of characters - body parts and appearance
        ["eyes", "face", "hair", "hands", "voice", "appearance", "expression", "smile", "frown", "head", "lips", "mouth", "nose", "chin", "cheeks", "forehead", "brow", "shoulders", "arms", "fingers", "legs", "feet", "height", "build", "complexion", "skin", "beard", "moustache", "mustache"],
        
        # How characters interact - relationship and movement words
        ["with", "to", "from", "beside", "near", "towards", "toward", "against", "between", "among", "alongside", "opposite", "behind", "before", "after", "around", "beneath", "above", "below", "across", "through", "past", "beyond", "within", "without", "upon", "under", "over"],
        
        # Story telling words - narrative techniques
        ["narrator", "tells", "describes", "reveals", "suggests", "implies", "explains", "recounts", "relates", "mentions", "states", "declares", "announces", "proclaims", "whispers", "murmurs", "shouts", "exclaims", "cries", "speaks", "says", "replies", "responds", "answers", "asks", "questions", "inquires"],
        
        # Common themes in literature - emotional and plot elements
        ["love", "hate", "desire", "passion", "conflict", "struggle", "journey", "adventure", "romance", "tragedy", "comedy", "drama", "mystery", "secret", "betrayal", "loyalty", "friendship", "family", "marriage", "death", "life", "birth", "childhood", "youth", "age", "time", "memory", "loss", "gain", "hope", "despair", "joy", "sorrow", "anger", "peace", "war", "freedom", "slavery", "power", "weakness"],
        
        # Titles that appear before names - comprehensive list of honorifics and professional titles
        ["mr", "mrs", "miss", "ms", "dr", "doctor", "prof", "professor", "lord", "lady", "sir", "dame", "baron", "count", "duke", "duchess", "earl", "marquis", "viscount", "king", "queen", "prince", "princess", "captain", "major", "colonel", "general", "admiral", "sergeant", "lieutenant", "commander", "father", "mother", "brother", "sister", "reverend", "rev", "bishop", "archbishop", "cardinal", "pope", "judge", "justice", "magistrate", "chancellor", "minister", "president", "senator", "governor", "chief", "director", "chairman", "mayor", "sheriff", "constable", "inspector", "detective", "master", "mistress", "mister", "madam", "madame", "monsieur", "signor", "signora", "herr", "frau"]
    ]

    # Combine all context words into one big list
    all_contexts = [word for category in literary_contexts for word in category]

    # Split the text into individual words for analysis
    text_words = text.lower().split()
    filtered_characters = {} # Dictionary to store only the real characters

    for name, count in name_count.items(): # Go through each potential character name
        if count < 2:  # Must appear at least twice to be considered a real character
            continue
            
        name_lower = name.lower() # Make name lowercase for comparison
        character_score = 0 # Start with zero points
        
        # Find all positions where this name appears in the text
        name_positions = [i for i, word in enumerate(text_words) if name_lower in word.lower()]
        
        # Look at the context around each mention of this name
        for pos in name_positions:

            # Check 3 words before and after each mention
            context_start = max(0, pos - 3)
            context_end = min(len(text_words), pos + 4)
            context_words = text_words[context_start:context_end]
            
            # Give points for appearing near literary context words
            for context_word in context_words:
                if context_word in all_contexts:
                    character_score += 1
            
            # Extra points for possessive forms (John's, Mary's)
            if pos < len(text_words) - 1 and text_words[pos + 1].startswith("'"):
                character_score += 2
                
            # Extra points for appearing with titles (Mr. John, Lady Mary)
            if pos > 0 and text_words[pos - 1] in ["mr", "mrs", "miss", "lord", "lady", "sir", "dr", "doctor", "prof", "professor", "captain", "major", "colonel", "general", "admiral", "father", "reverend", "judge", "president", "senator", "governor", "chief", "director", "chairman", "mayor", "sheriff", "inspector", "detective", "master", "mistress"]:
                character_score += 3
        
        # Calculate final score (how good the context is × how often they appear)
        final_score = character_score * count
        
        # Only keep characters that score well enough to be real characters
        if final_score >= 8:  # Minimum score to be considered a real character
            filtered_characters[name] = count

    name_count = filtered_characters  # Use only the filtered real characters

    # Analyse relationships between the characters we found
    # This looks for family, romantic, friendship and other connections
    character_list = list(filtered_characters.keys())  # Get just the character names as a list
    relationship_analysis = analyse_relationships(text, character_list)  # Run relationship detection on our filtered characters

    # Convert tuple relationships to string format for JSON
    string_relationships = [] # Empty list to store relationship pairs as text strings
    for rel in relationships: # Loop through each character pair tuple
        string_relationships.append(f"{rel[0]}, {rel[1]}")  # Convert ("Elizabeth", "Darcy") to "Elizabeth, Darcy"

    relationship_count = Counter(string_relationships)  # Count how often each relationship pair appears
        
    # Calculate average sentiment for each character
    character_avg_sentiments = {}
    for char_name, sentiment_scores in character_sentiments.items():
        if sentiment_scores:  # Make sure we have sentiment data
            avg_sentiment = sum(sentiment_scores) / len(sentiment_scores)
            character_avg_sentiments[char_name] = round(avg_sentiment, 3)




    # textstat calculates reading difficulty: counts sentence length + syllables per word
    reading_level = {
    "flesch_score": textstat.flesch_reading_ease(text),
    # Returns 0-100 score: 100=very easy (kids), 0=very hard (academic)

    "reading_level": textstat.flesch_kincaid_grade(text),
    # textstat calculates reading level (US grade system but still useful as difficulty indicator)
    # Returns number like 8.5 = Year 9 level, 12.0 = A-Level, 16+ = university level

    "complexity": "Easy" if textstat.flesch_reading_ease(text) > 60 else "Moderate" if textstat.flesch_reading_ease(text) > 30 else "Difficult"
    } # Convert flesch score to simple label: >60="Easy", 30-60="Moderate", <30="Difficult"



    # Return all NLP analysis results as a dictionary to send back to the frontend JavaScript
    # I.e. Package all analysis results into JSON format for the frontend to display
    return {
        "character_count": name_count,
        "relationship_count": relationship_count,
        "overall_sentiment": overall_sentiment,
        "character_sentiments": character_avg_sentiments,
        "themes": theme_list, # Sends themes to frontend - YAKE! - should change to keywords instead now... 
        "literary_themes": theme_analysis,  # Theme analysis results - Word2Vec
        "reading_level": reading_level, # TEXTSTAT
        "colour_symbolism": colour_analysis,
        "emotion_analysis": emotion_analysis, 
        "emotion_palette": emotion_palette,
        "character_relationships": relationship_analysis
    }

if __name__ == "__main__": # Only run if this file is run directly
    literary_app.run(debug=True) # Start the Flask Server