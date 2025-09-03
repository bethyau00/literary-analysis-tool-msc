# A comprehensive Literary Emotion Database
# Emotion detection for generating author-specific colour palettes - each emotion category contains nuanced variations and literary synonyms

# THE PRIMARY EMOTIONS
# SADNESS SPECTRUM - From gentle melancholy to devastating grief
SADNESS_EMOTIONS = {
    "melancholy_wistfulness": ["melancholy", "wistful", "pensive", "contemplative", "reflective", "brooding", "mournful"],
    "sorrow_grief": ["sorrow", "grief", "anguish", "heartache", "mourning", "bereavement", "lamentation"],
    "despair_hopelessness": ["despair", "hopeless", "desolate", "forlorn", "abandoned", "devastated", "inconsolable"],
    "loneliness_isolation": ["lonely", "solitary", "isolated", "forsaken", "alienated", "estranged", "withdrawn"],
    "regret_remorse": ["regret", "remorse", "repentance", "contrition", "penitence", "rue", "lament"]
}

# JOY SPECTRUM - From contentment to ecstatic bliss
JOY_EMOTIONS = {
    "happiness_contentment": ["happy", "content", "satisfied", "pleased", "cheerful", "glad", "delighted"],
    "euphoria_ecstasy": ["euphoric", "ecstatic", "rapturous", "blissful", "exhilarated", "jubilant", "elated"],
    "serenity_peace": ["serene", "peaceful", "tranquil", "calm", "placid", "composed", "harmonious"],
    "excitement_enthusiasm": ["excited", "enthusiastic", "animated", "spirited", "vibrant", "exuberant", "vivacious"],
    "triumph_victory": ["triumphant", "victorious", "conquering", "successful", "accomplished", "proud", "glorious"]
}

# LOVE SPECTRUM - From tender affection to consuming passion
LOVE_EMOTIONS = {
    "tender_affection": ["tender", "gentle", "fond", "caring", "devoted", "cherishing", "doting"],
    "passionate_desire": ["passionate", "ardent", "fervent", "intense", "burning", "consuming", "fiery"],
    "romantic_love": ["romantic", "amorous", "enamored", "smitten", "infatuated", "enchanted", "captivated"],
    "longing_yearning": ["longing", "yearning", "craving", "pining", "aching", "thirsting", "hungering"],
    "devotion_loyalty": ["devoted", "loyal", "faithful", "constant", "steadfast", "true", "unwavering"]
}

# ANGER SPECTRUM - From irritation to murderous rage
ANGER_EMOTIONS = {
    "irritation_annoyance": ["irritated", "annoyed", "vexed", "irked", "frustrated", "exasperated", "agitated"],
    "anger_wrath": ["angry", "wrathful", "furious", "livid", "incensed", "indignant", "outraged"],
    "rage_fury": ["enraged", "furious", "raging", "seething", "blazing", "tempestuous", "volcanic"],
    "hatred_loathing": ["hatred", "loathing", "abhorrence", "detestation", "revulsion", "contempt", "disgust"],
    "vengeance_retribution": ["vengeful", "vindictive", "retaliatory", "spiteful", "malicious", "ruthless", "merciless"]
}

# FEAR SPECTRUM - From unease to paralyzing terror
FEAR_EMOTIONS = {
    "unease_anxiety": ["uneasy", "anxious", "worried", "nervous", "apprehensive", "troubled", "restless"],
    "fear_dread": ["fearful", "afraid", "dreading", "terrified", "scared", "frightened", "alarmed"],
    "horror_terror": ["horrified", "terrorized", "petrified", "aghast", "appalled", "shocked", "stunned"],
    "panic_hysteria": ["panicked", "hysterical", "frantic", "frenzied", "desperate", "overwhelmed", "distraught"],
    "foreboding_doom": ["foreboding", "ominous", "portentous", "menacing", "threatening", "sinister", "dark"]
}

# COMPLEX EMOTIONS
# NOSTALGIA & MEMORY - Bittersweet connections to the past
NOSTALGIA_EMOTIONS = {
    "nostalgia_reminiscence": ["nostalgic", "reminiscent", "remembering", "recalling", "retrospective", "evocative"],
    "bittersweet_poignant": ["bittersweet", "poignant", "touching", "moving", "heartrending", "emotional"],
    "homesickness_displacement": ["homesick", "displaced", "rootless", "wandering", "exile", "estranged"],
    "lost_youth": ["youthful", "innocent", "bygone", "vanished", "faded", "departed", "gone"]
}

# MYSTERY & INTRIGUE - The unknown and enigmatic
MYSTERY_EMOTIONS = {
    "mystery_enigma": ["mysterious", "enigmatic", "cryptic", "puzzling", "perplexing", "baffling", "inscrutable"],
    "suspense_tension": ["suspenseful", "tense", "thrilling", "gripping", "compelling", "breathless", "edge"],
    "secrets_hidden": ["secretive", "hidden", "concealed", "covert", "clandestine", "furtive", "shadowy"],
    "intrigue_fascination": ["intriguing", "fascinating", "captivating", "mesmerizing", "spellbinding", "enthralling"]
}

# SPIRITUAL & TRANSCENDENT - Beyond the material world
SPIRITUAL_EMOTIONS = {
    "awe_wonder": ["awe", "wonder", "amazement", "reverence", "veneration", "worship", "admiration"],
    "transcendence_sublime": ["transcendent", "sublime", "ethereal", "heavenly", "divine", "celestial", "sacred"],
    "enlightenment_wisdom": ["enlightened", "wise", "illuminated", "insightful", "profound", "deep", "knowing"],
    "mystical_otherworldly": ["mystical", "otherworldly", "supernatural", "spiritual", "metaphysical", "cosmic"]
}

# SOCIAL EMOTIONS - Human connections and relationships
SOCIAL_EMOTIONS = {
    "belonging_connection": ["belonging", "connected", "united", "bonded", "close", "intimate", "together"],
    "rejection_abandonment": ["rejected", "abandoned", "excluded", "ostracized", "shunned", "ignored", "dismissed"],
    "empathy_compassion": ["empathetic", "compassionate", "understanding", "sympathetic", "caring", "kind", "gentle"],
    "jealousy_envy": ["jealous", "envious", "covetous", "resentful", "bitter", "grudging", "spiteful"],
    "pride_dignity": ["proud", "dignified", "noble", "honorable", "worthy", "esteemed", "respected"]
}

# PSYCHOLOGICAL STATES - Mental and emotional conditions
PSYCHOLOGICAL_EMOTIONS = {
    "confusion_bewilderment": ["confused", "bewildered", "perplexed", "puzzled", "disoriented", "lost", "uncertain"],
    "clarity_understanding": ["clear", "lucid", "comprehending", "aware", "conscious", "perceptive", "sharp"],
    "madness_insanity": ["mad", "insane", "deranged", "unhinged", "crazed", "demented", "lunatic"],
    "obsession_fixation": ["obsessed", "fixated", "consumed", "preoccupied", "haunted", "possessed", "driven"],
    "guilt_shame": ["guilty", "ashamed", "remorseful", "regretful", "contrite", "penitent", "mortified"]
}

# PHYSICAL MANIFESTATIONS - Emotions expressed through the body
PHYSICAL_EMOTIONS = {
    "exhaustion_weariness": ["exhausted", "weary", "tired", "drained", "depleted", "spent", "fatigued"],
    "vitality_energy": ["vital", "energetic", "vigorous", "dynamic", "spirited", "lively", "animated"],
    "tension_stress": ["tense", "stressed", "strained", "tight", "rigid", "pressured", "burdened"],
    "relaxation_ease": ["relaxed", "easy", "comfortable", "loose", "fluid", "natural", "effortless"]
}

# ========== MASTER EMOTION DICTIONARY ==========
# Combines all emotion categories for easy access

ALL_EMOTIONS = {}

# Combine all emotion dictionaries
emotion_categories = [
    SADNESS_EMOTIONS, JOY_EMOTIONS, LOVE_EMOTIONS, ANGER_EMOTIONS, FEAR_EMOTIONS,
    NOSTALGIA_EMOTIONS, MYSTERY_EMOTIONS, SPIRITUAL_EMOTIONS, SOCIAL_EMOTIONS,
    PSYCHOLOGICAL_EMOTIONS, PHYSICAL_EMOTIONS
]

for category in emotion_categories:
    ALL_EMOTIONS.update(category)

# EMOTION-TO-COLOUR MAPPING
# Sophisticated colour psychology for generating author palettes

EMOTION_COLOURS = {
    # SADNESS SPECTRUM - Blues, greys, muted tones
    "melancholy_wistfulness": ["#1e3a8a", "#1e40af", "#2563eb", "#3b82f6"],  # Deep to medium blues
    "sorrow_grief": ["#1f2937", "#374151", "#4b5563", "#6b7280"],           # Dark greys
    "despair_hopelessness": ["#111827", "#1f2937", "#374151"],               # Very dark greys/blacks
    "loneliness_isolation": ["#475569", "#64748b", "#94a3b8"],               # Cool greys
    "regret_remorse": ["#312e81", "#3730a3", "#4338ca"],                     # Deep purples
    
    # JOY SPECTRUM - Yellows, golds, bright tones
    "happiness_contentment": ["#fbbf24", "#f59e0b", "#d97706", "#92400e"],   # Warm yellows/oranges
    "euphoria_ecstasy": ["#fde047", "#facc15", "#eab308", "#ca8a04"],        # Bright yellows
    "serenity_peace": ["#10b981", "#059669", "#047857", "#065f46"],          # Soft greens
    "excitement_enthusiasm": ["#f97316", "#ea580c", "#dc2626"],               # Vibrant oranges/reds
    "triumph_victory": ["#a855f7", "#9333ea", "#7c3aed"],                    # Royal purples
    
    # LOVE SPECTRUM - Reds, pinks, warm tones
    "tender_affection": ["#fda4af", "#fb7185", "#f43f5e", "#e11d48"],        # Soft to medium pinks
    "passionate_desire": ["#dc2626", "#b91c1c", "#991b1b", "#7f1d1d"],       # Deep reds
    "romantic_love": ["#ec4899", "#db2777", "#be185d", "#9d174d"],           # Rose/magenta
    "longing_yearning": ["#c2410c", "#ea580c", "#f97316"],                   # Warm oranges
    "devotion_loyalty": ["#7c2d12", "#92400e", "#a16207"],                   # Earth tones
    
    # ANGER SPECTRUM - Reds, oranges, intense tones
    "irritation_annoyance": ["#f97316", "#ea580c", "#dc2626"],               # Orange to red
    "anger_wrath": ["#dc2626", "#b91c1c", "#991b1b"],                        # Classic reds
    "rage_fury": ["#7f1d1d", "#991b1b", "#b91c1c"],                          # Dark intense reds
    "hatred_loathing": ["#450a0a", "#7f1d1d", "#991b1b"],                    # Very dark reds
    "vengeance_retribution": ["#1f2937", "#dc2626", "#450a0a"],              # Black and red
    
    # FEAR SPECTRUM - Dark tones, purples, blacks
    "unease_anxiety": ["#6b7280", "#9ca3af", "#d1d5db"],                     # Light greys
    "fear_dread": ["#4b5563", "#374151", "#1f2937"],                         # Medium greys
    "horror_terror": ["#111827", "#1f2937", "#450a0a"],                      # Very dark tones
    "panic_hysteria": ["#7c2d12", "#92400e", "#a16207"],                     # Muddy browns
    "foreboding_doom": ["#18181b", "#27272a", "#3f3f46"],                    # Near blacks
    
    # COMPLEX EMOTIONS
    "nostalgia_reminiscence": ["#a855f7", "#9333ea", "#7c3aed", "#6366f1"],  # Purple spectrum
    "bittersweet_poignant": ["#8b5cf6", "#a78bfa", "#c4b5fd"],               # Soft purples
    "homesickness_displacement": ["#64748b", "#94a3b8", "#cbd5e1"],          # Muted blues/greys
    "lost_youth": ["#fbbf24", "#f59e0b", "#d97706"],                         # Faded golds
    
    "mystery_enigma": ["#374151", "#4b5563", "#6b7280"],                     # Mystery greys
    "suspense_tension": ["#1f2937", "#374151", "#4b5563"],                   # Darker greys
    "secrets_hidden": ["#111827", "#1f2937", "#374151"],                     # Deep shadows
    "intrigue_fascination": ["#581c87", "#6b21a8", "#7c3aed"],               # Deep purples
    
    "awe_wonder": ["#0ea5e9", "#0284c7", "#0369a1"],                         # Sky blues
    "transcendence_sublime": ["#f8fafc", "#f1f5f9", "#e2e8f0"],              # Pure whites/silvers
    "enlightenment_wisdom": ["#fbbf24", "#f59e0b", "#d97706"],               # Golden wisdom
    "mystical_otherworldly": ["#581c87", "#6b21a8", "#7c3aed"],              # Mystical purples
    
    "belonging_connection": ["#059669", "#047857", "#065f46"],                # Connection greens
    "rejection_abandonment": ["#6b7280", "#9ca3af", "#d1d5db"],              # Cold greys
    "empathy_compassion": ["#10b981", "#34d399", "#6ee7b7"],                 # Warm greens
    "jealousy_envy": ["#15803d", "#166534", "#14532d"],                      # Dark greens
    "pride_dignity": ["#7c2d12", "#92400e", "#a16207"],                      # Rich browns
    
    "confusion_bewilderment": ["#9ca3af", "#d1d5db", "#e5e7eb"],             # Unclear greys
    "clarity_understanding": ["#fbbf24", "#f59e0b", "#d97706"],              # Clear golds
    "madness_insanity": ["#7f1d1d", "#dc2626", "#450a0a"],                  # Chaotic reds
    "obsession_fixation": ["#581c87", "#6b21a8", "#7c3aed"],                # Intense purples
    "guilt_shame": ["#4b5563", "#6b7280", "#9ca3af"],                       # Guilty greys
    
    "exhaustion_weariness": ["#78716c", "#a8a29e", "#d6d3d1"],              # Tired earth tones
    "vitality_energy": ["#16a34a", "#15803d", "#166534"],                   # Vibrant greens
    "tension_stress": ["#dc2626", "#f97316", "#ea580c"],                     # Stressed reds/oranges
    "relaxation_ease": ["#10b981", "#34d399", "#6ee7b7"]                     # Calm greens
}