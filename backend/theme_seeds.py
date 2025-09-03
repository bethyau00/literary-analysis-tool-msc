# Comprehensive Literary Theme Database - Expandable Analysis System
# Add new themes here without touching the main analysis code
# Each theme needs 5-7 seed words for optimal Word2Vec expansion results

# ========== UNIVERSAL LITERARY THEMES ==========
# These themes appear across all genres and time periods

SEED_THEMES = {
    # ======= CORE HUMAN EMOTIONS ======
    "love_romance": ["love", "heart", "romance", "affection", "adore", "passion", "desire"],
    "hate_anger": ["hate", "anger", "rage", "fury", "wrath", "resentment", "spite"],
    "fear_terror": ["fear", "afraid", "terror", "dread", "anxiety", "panic", "horror"],
    "joy_happiness": ["joy", "happiness", "delight", "bliss", "cheerful", "merry", "glad"],
    "sadness_melancholy": ["sadness", "melancholy", "sorrow", "grief", "despair", "gloom", "tears"],
    "hope_optimism": ["hope", "optimism", "faith", "confidence", "aspiration", "expectation"],
    "despair_hopelessness": ["despair", "hopeless", "desperation", "despondent", "anguish"],
    
    # ===== RELATIONSHIPS & SOCIAL BONDS =====
    "family_kinship": ["family", "mother", "father", "sister", "brother", "child", "parent"],
    "friendship_companionship": ["friend", "friendship", "companion", "ally", "bond", "camaraderie"],
    "betrayal_loyalty": ["betray", "loyal", "trust", "faithful", "deceive", "truth", "lie"],
    "jealousy_envy": ["jealous", "envy", "envious", "covet", "resentment", "bitter", "grudge"],
    "isolation_loneliness": ["alone", "lonely", "solitude", "isolated", "abandoned", "forsaken"],
    "rivalry_competition": ["rival", "compete", "enemy", "opponent", "adversary", "contest"],
    
    # ====== LIFE STAGES & TIME ======
    "birth_creation": ["birth", "born", "creation", "beginning", "origin", "genesis", "start"],
    "childhood_innocence": ["child", "innocent", "pure", "naive", "youth", "young", "tender"],
    "coming_of_age": ["grow", "mature", "adolescent", "teenager", "transition", "adult"],
    "old_age_wisdom": ["old", "aged", "elderly", "wise", "experience", "veteran", "ancient"],
    "death_mortality": ["death", "die", "grave", "funeral", "tomb", "mortality", "perish"],
    "time_memory": ["time", "past", "memory", "remember", "forget", "history", "nostalgia"],
    "seasons_cycles": ["spring", "summer", "autumn", "winter", "season", "cycle", "renewal"],
    
    # ====== SOCIAL & POLITICAL THEMES =======
    "power_authority": ["power", "authority", "control", "dominance", "rule", "command", "reign"],
    "social_class": ["class", "society", "gentleman", "lady", "servant", "rank", "status"],
    "justice_injustice": ["justice", "fair", "wrong", "law", "judge", "guilt", "innocent"],
    "freedom_oppression": ["freedom", "liberty", "prison", "escape", "captive", "bound", "slavery"],
    "war_conflict": ["war", "battle", "fight", "soldier", "combat", "violence", "struggle"],
    "peace_harmony": ["peace", "harmony", "calm", "tranquil", "serene", "unity", "accord"],
    "revolution_change": ["revolution", "change", "reform", "transformation", "uprising"],
    "tradition_conservatism": ["tradition", "custom", "heritage", "conventional", "established"],
    
    # ======= MORAL & PHILOSOPHICAL THEMES =====
    "good_evil": ["good", "evil", "wicked", "virtue", "sin", "moral", "corrupt"],
    "honor_duty": ["honor", "duty", "noble", "virtue", "dignity", "respect", "courage"],
    "appearance_reality": ["appear", "seem", "truth", "false", "mask", "hidden", "reveal"],
    "knowledge_ignorance": ["know", "learn", "wise", "ignorant", "education", "understand"],
    "revenge_forgiveness": ["revenge", "vengeance", "forgive", "mercy", "pardon", "retribution"],
    "guilt_redemption": ["guilt", "shame", "redemption", "atonement", "repentance", "salvation"],
    "fate_free_will": ["fate", "destiny", "choice", "decide", "predetermined", "fortune"],
    "order_chaos": ["order", "chaos", "organize", "disorder", "structure", "anarchy"],
    
    # ======= IDENTITY & PSYCHOLOGY =====
    "identity_self": ["identity", "self", "character", "personality", "individual", "unique"],
    "madness_sanity": ["mad", "insane", "crazy", "reason", "rational", "mind", "mental"],
    "alienation_belonging": ["alienate", "outcast", "stranger", "belong", "acceptance", "exile"],
    "pride_humility": ["pride", "proud", "arrogance", "humble", "modesty", "vanity"],
    "ambition_contentment": ["ambition", "success", "achieve", "goal", "satisfaction", "content"],
    "illusion_truth": ["illusion", "dream", "fantasy", "reality", "truth", "delusion"],
    "consciousness_unconscious": ["conscious", "aware", "unconscious", "subconscious", "mind"],
    
    # ======= MATERIAL & SPIRITUAL WORLD =====
    "wealth_poverty": ["rich", "wealthy", "poor", "poverty", "money", "fortune", "destitute"],
    "materialism_spirituality": ["material", "possession", "spiritual", "soul", "worldly", "divine"],
    "religion_faith": ["god", "prayer", "church", "heaven", "faith", "divine", "sacred"],
    "science_superstition": ["science", "rational", "superstition", "magic", "supernatural"],
    "civilization_wilderness": ["city", "civilized", "culture", "wild", "primitive", "savage"],
    "technology_nature": ["machine", "technology", "artificial", "natural", "organic"],
    
    # ====== SETTING & ATMOSPHERE =====
    "nature_environment": ["nature", "forest", "tree", "garden", "flower", "river", "mountain"],
    "urban_city": ["city", "town", "street", "building", "urban", "metropolitan"],
    "domestic_home": ["home", "house", "family", "domestic", "hearth", "comfort", "safety"],
    "journey_travel": ["journey", "travel", "road", "path", "adventure", "voyage", "quest"],
    "confinement_space": ["confined", "trapped", "prison", "cage", "space", "room", "claustrophobic"],
    
    # ====== GENDER & SOCIETY =====
    "gender_roles": ["woman", "man", "feminine", "masculine", "gender", "role", "expectation"],
    "marriage_courtship": ["marriage", "wedding", "bride", "groom", "courtship", "proposal"],
    "motherhood_fatherhood": ["mother", "maternal", "father", "paternal", "parent", "nurture"],
    "beauty_ugliness": ["beautiful", "beauty", "ugly", "attractive", "hideous", "lovely"],
    
    # ===== WORK & SOCIETY =======
    "work_labour": ["work", "labour", "job", "career", "profession", "occupation", "toil"],
    "leisure_pleasure": ["leisure", "pleasure", "entertainment", "fun", "recreation", "relaxation"],
    "education_learning": ["education", "school", "learn", "teach", "knowledge", "study"],
    "art_creativity": ["art", "artist", "creative", "imagination", "inspiration", "beauty"],
    
    # ===== COMMUNICATION & LANGUAGE ======
    "truth_lies": ["truth", "honest", "lie", "deception", "falsehood", "sincere"],
    "silence_speech": ["silence", "quiet", "speak", "voice", "word", "communicate"],
    "secrets_revelation": ["secret", "hidden", "reveal", "confess", "disclose", "mystery"],
    
    # ===== PHYSICAL & METAPHYSICAL =======
    "health_sickness": ["health", "sick", "disease", "cure", "medicine", "healing", "illness"],
    "strength_weakness": ["strong", "strength", "weak", "weakness", "power", "feeble"],
    "light_darkness": ["light", "bright", "dark", "darkness", "shadow", "illuminate"],
    "fire_water": ["fire", "flame", "burn", "water", "flow", "ocean", "river"],
}


# ========== GENRE-SPECIFIC THEME SETS ===================
# These can be combined with universal themes for specialised analysis

# Gothic Literature Themes (Frankenstein, Dracula, The Castle of Otranto, Carmilla)
GOTHIC_THEMES = {
    "supernatural_occult": ["ghost", "spirit", "haunted", "phantom", "supernatural", "occult", "paranormal"],
    "gothic_atmosphere": ["dark", "shadow", "mysterious", "eerie", "sinister", "foreboding", "ominous"],
    "decay_ruin": ["decay", "ruin", "crumble", "deteriorate", "abandoned", "desolate", "dilapidated"],
    "madness_hysteria": ["madness", "hysteria", "insanity", "delirium", "frenzy", "unhinged"],
    "horror_terror": ["horror", "terror", "dread", "frightening", "terrifying", "nightmarish"],
    "imprisonment_confinement": ["imprisoned", "confined", "trapped", "dungeon", "cell", "captive"],
    "forbidden_taboo": ["forbidden", "taboo", "cursed", "damned", "unholy", "profane"],
    "ancestral_past": ["ancestor", "heritage", "bloodline", "curse", "legacy", "generations"],
    "castle_mansion": ["castle", "mansion", "tower", "chamber", "corridor", "vault"],
    "storm_tempest": ["storm", "tempest", "thunder", "lightning", "wild", "turbulent"]
}

# Romance Literature Themes (Pride & Prejudice, Jane Eyre, Sense & Sensibility)  
ROMANCE_THEMES = {
    "courtship_wooing": ["courtship", "wooing", "proposal", "engagement", "suitor", "admirer"],
    "obstacles_to_love": ["obstacle", "barrier", "forbidden", "impediment", "difficulty", "separation"],
    "misunderstanding_reconciliation": ["misunderstand", "quarrel", "reconcile", "forgive", "reunite"],
    "social_expectations": ["propriety", "decorum", "scandal", "reputation", "society", "etiquette"],
    "emotional_sensitivity": ["feeling", "emotion", "sentiment", "tender", "affection", "devotion"],
    "happy_ending": ["happiness", "joy", "unite", "together", "bliss", "contentment"],
    "domestic_bliss": ["domestic", "home", "hearth", "comfort", "peaceful", "settled"],
    "passionate_love": ["passion", "ardent", "intense", "fervent", "burning", "consuming"]
}

# Detective/Mystery Themes (Sherlock Holmes, Agatha Christie)
MYSTERY_THEMES = {
    "crime_murder": ["crime", "murder", "theft", "robbery", "criminal", "victim"],
    "investigation_clues": ["investigate", "clue", "evidence", "suspect", "detective", "solve"],
    "deception_disguise": ["deceive", "disguise", "mask", "false", "pretend", "impersonate"],
    "revelation_discovery": ["reveal", "discover", "uncover", "expose", "truth", "solution"],
    "suspicion_doubt": ["suspect", "doubt", "suspicious", "question", "uncertain", "mistrust"]
}

# Science Fiction Themes (Frankenstein, Jekyll & Hyde)
SCIENCE_FICTION_THEMES = {
    "scientific_experiment": ["science", "experiment", "laboratory", "research", "discovery", "invention"],
    "artificial_creation": ["artificial", "created", "manufactured", "synthetic", "mechanical"],
    "future_progress": ["future", "progress", "advancement", "evolution", "development"],
    "ethical_consequences": ["consequence", "responsibility", "ethics", "moral", "dangerous", "warning"],
    "human_vs_machine": ["human", "machine", "artificial", "natural", "mechanical", "organic"]
}

# War Literature Themes (All Quiet on the Western Front, The Things They Carried)
WAR_THEMES = {
    "battle_combat": ["battle", "combat", "fight", "warfare", "conflict", "engagement"],
    "brotherhood_camaraderie": ["brother", "comrade", "companion", "solidarity", "bond", "unit"],
    "trauma_shellshock": ["trauma", "shock", "wounded", "damaged", "broken", "scarred"],
    "heroism_cowardice": ["hero", "brave", "courage", "coward", "fear", "valor"],
    "home_front": ["home", "letter", "family", "civilian", "homeland", "return"],
    "futility_waste": ["futile", "waste", "meaningless", "pointless", "senseless", "tragic"]
}

# Colonial/Postcolonial Themes (Heart of Darkness, Things Fall Apart)
COLONIAL_THEMES = {
    "colonialism_imperialism": ["colonial", "empire", "native", "indigenous", "foreign", "invasion"],
    "cultural_clash": ["culture", "tradition", "custom", "clash", "conflict", "difference"],
    "exploitation_oppression": ["exploit", "oppress", "dominate", "control", "subjugate"],
    "identity_displacement": ["identity", "displaced", "exile", "alienated", "rootless", "belonging"],
    "resistance_rebellion": ["resist", "rebel", "fight", "oppose", "defy", "uprising"]
}




