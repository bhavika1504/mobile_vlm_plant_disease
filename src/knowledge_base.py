"""
knowledge_base.py — Hindi advisory knowledge base for 38 PlantVillage classes.

Each entry contains:
    crop      — crop name in Hindi
    disease   — disease name in Hindi
    symptoms  — symptom description in Hindi
    treatment — treatment recommendation in Hindi

Hand-curated. Not yet agronomist-validated (known limitation).
"""

KB_HINDI = {
    "Apple___Apple_scab": {
        "crop": "सेब", "disease": "सेब का पपड़ी रोग",
        "symptoms": "पत्तियों और फल पर काले पपड़ीदार धब्बे; फल विकृत हो जाते हैं।",
        "treatment": "कली फूटने पर कैप्टन या माइक्लोबुटानिल फफूंदनाशक लगाएं; संक्रमित पत्तियाँ हटाएं।"
    },
    "Apple___Black_rot": {
        "crop": "सेब", "disease": "काला सड़न रोग",
        "symptoms": "पत्तियों पर गोल भूरे घाव; फल सड़ जाता है।",
        "treatment": "संक्रमित शाखाएं काटें; कैप्टन फफूंदनाशक लगाएं।"
    },
    "Apple___Cedar_apple_rust": {
        "crop": "सेब", "disease": "देवदार-सेब जंग रोग",
        "symptoms": "पत्तियों पर पीले-नारंगी धब्बे; फल विकृत।",
        "treatment": "निकट के देवदार पेड़ हटाएं; शुरुआती वसंत में माइक्लोबुटानिल लगाएं।"
    },
    "Apple___healthy": {
        "crop": "सेब", "disease": "स्वस्थ",
        "symptoms": "कोई रोग नहीं।",
        "treatment": "नियमित निगरानी जारी रखें।"
    },
    "Blueberry___healthy": {
        "crop": "ब्लूबेरी", "disease": "स्वस्थ",
        "symptoms": "कोई रोग नहीं।",
        "treatment": "नियमित निगरानी जारी रखें।"
    },
    "Cherry_(including_sour)___Powdery_mildew": {
        "crop": "चेरी", "disease": "चूर्णी फफूंद रोग",
        "symptoms": "पत्तियों और तनों पर सफेद पाउडर जैसी वृद्धि।",
        "treatment": "सल्फर आधारित फफूंदनाशक लगाएं; वायु संचार सुधारें।"
    },
    "Cherry_(including_sour)___healthy": {
        "crop": "चेरी", "disease": "स्वस्थ",
        "symptoms": "कोई रोग नहीं।",
        "treatment": "नियमित निगरानी जारी रखें।"
    },
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": {
        "crop": "मक्का", "disease": "धूसर पत्ती धब्बा रोग",
        "symptoms": "पत्ती शिराओं के बीच लंबे आयताकार धूसर घाव।",
        "treatment": "प्रतिरोधी किस्में उगाएं; फसल चक्र अपनाएं।"
    },
    "Corn_(maize)___Common_rust_": {
        "crop": "मक्का", "disease": "सामान्य जंग रोग",
        "symptoms": "दोनों पत्ती सतहों पर लाल-भूरे फुंसियाँ।",
        "treatment": "प्रतिरोधी किस्में उपयोग करें; आवश्यकता पर फफूंदनाशक लगाएं।"
    },
    "Corn_(maize)___Northern_Leaf_Blight": {
        "crop": "मक्का", "disease": "उत्तरी पत्ती झुलसा रोग",
        "symptoms": "पत्तियों पर लंबे सिगार के आकार के धूसर-हरे घाव।",
        "treatment": "प्रतिरोधी किस्में लगाएं; गैर-मेजबान फसलों से चक्र अपनाएं।"
    },
    "Corn_(maize)___healthy": {
        "crop": "मक्का", "disease": "स्वस्थ",
        "symptoms": "कोई रोग नहीं।",
        "treatment": "नियमित निगरानी जारी रखें।"
    },
    "Grape___Black_rot": {
        "crop": "अंगूर", "disease": "काला सड़न रोग",
        "symptoms": "पत्तियों पर भूरे गोल घाव; काले सिकुड़े जामुन।",
        "treatment": "सूखे जामुन हटाएं; मैंकोजेब या माइक्लोबुटानिल लगाएं।"
    },
    "Grape___Esca_(Black_Measles)": {
        "crop": "अंगूर", "disease": "एस्का (काली खसरा) रोग",
        "symptoms": "जामुन पर काले धब्बे; पत्तियों पर बाघ-धारी पैटर्न।",
        "treatment": "संक्रमित बेलें हटाएं; गीले मौसम में छंटाई न करें।"
    },
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "crop": "अंगूर", "disease": "पत्ती झुलसा रोग",
        "symptoms": "पत्तियों पर अनियमित भूरे धब्बे; समय से पहले पत्ती गिरना।",
        "treatment": "तांबा फफूंदनाशक लगाएं; वायु संचार सुधारें।"
    },
    "Grape___healthy": {
        "crop": "अंगूर", "disease": "स्वस्थ",
        "symptoms": "कोई रोग नहीं।",
        "treatment": "नियमित निगरानी जारी रखें।"
    },
    "Orange___Haunglongbing_(Citrus_greening)": {
        "crop": "संतरा", "disease": "नींबू हरियाली रोग",
        "symptoms": "पीली शाखाएं; विकृत कड़वे फल; पेड़ का ह्रास।",
        "treatment": "संक्रमित पेड़ हटाएं; एशियाई नींबू सिला कीट नियंत्रण करें।"
    },
    "Peach___Bacterial_spot": {
        "crop": "आड़ू", "disease": "जीवाणु धब्बा रोग",
        "symptoms": "पत्तियों और फल पर छोटे काले धब्बे।",
        "treatment": "तांबा जीवाणुनाशक लगाएं; प्रतिरोधी किस्में उपयोग करें।"
    },
    "Peach___healthy": {
        "crop": "आड़ू", "disease": "स्वस्थ",
        "symptoms": "कोई रोग नहीं।",
        "treatment": "नियमित निगरानी जारी रखें।"
    },
    "Pepper,_bell___Bacterial_spot": {
        "crop": "शिमला मिर्च", "disease": "जीवाणु धब्बा रोग",
        "symptoms": "पत्तियों पर छोटे पानी से भीगे धब्बे; फल पर उभरे निशान।",
        "treatment": "तांबा आधारित जीवाणुनाशक लगाएं; फसल चक्र अपनाएं।"
    },
    "Pepper,_bell___healthy": {
        "crop": "शिमला मिर्च", "disease": "स्वस्थ",
        "symptoms": "कोई रोग नहीं।",
        "treatment": "नियमित निगरानी जारी रखें।"
    },
    "Potato___Early_blight": {
        "crop": "आलू", "disease": "अगेती झुलसा रोग",
        "symptoms": "निचली पत्तियों पर संकेंद्रित छल्लों वाले भूरे धब्बे।",
        "treatment": "क्लोरोथेलोनिल फफूंदनाशक लगाएं; संक्रमित अवशेष हटाएं।"
    },
    "Potato___Late_blight": {
        "crop": "आलू", "disease": "पिछेती झुलसा रोग",
        "symptoms": "पत्तियों पर पानी से भीगे काले घाव; नीचे सफेद फफूंद।",
        "treatment": "रोकथाम के लिए फफूंदनाशक लगाएं; संक्रमित पौधे नष्ट करें।"
    },
    "Potato___healthy": {
        "crop": "आलू", "disease": "स्वस्थ",
        "symptoms": "कोई रोग नहीं।",
        "treatment": "नियमित निगरानी जारी रखें।"
    },
    "Raspberry___healthy": {
        "crop": "रास्पबेरी", "disease": "स्वस्थ",
        "symptoms": "कोई रोग नहीं।",
        "treatment": "नियमित निगरानी जारी रखें।"
    },
    "Soybean___healthy": {
        "crop": "सोयाबीन", "disease": "स्वस्थ",
        "symptoms": "कोई रोग नहीं।",
        "treatment": "नियमित निगरानी जारी रखें।"
    },
    "Squash___Powdery_mildew": {
        "crop": "कद्दू", "disease": "चूर्णी फफूंद रोग",
        "symptoms": "पत्तियों और तनों पर सफेद पाउडर की परत।",
        "treatment": "सल्फर या नीम आधारित फफूंदनाशक लगाएं।"
    },
    "Strawberry___Leaf_scorch": {
        "crop": "स्ट्रॉबेरी", "disease": "पत्ती झुलसा रोग",
        "symptoms": "पत्तियों पर बैंगनी-भूरे धब्बे; पत्तियाँ मुड़ जाती हैं।",
        "treatment": "संक्रमित पत्तियाँ हटाएं; फफूंदनाशक लगाएं।"
    },
    "Strawberry___healthy": {
        "crop": "स्ट्रॉबेरी", "disease": "स्वस्थ",
        "symptoms": "कोई रोग नहीं।",
        "treatment": "नियमित निगरानी जारी रखें।"
    },
    "Tomato___Bacterial_spot": {
        "crop": "टमाटर", "disease": "जीवाणु धब्बा रोग",
        "symptoms": "पत्तियों, तनों और फल पर छोटे काले धब्बे।",
        "treatment": "तांबा आधारित जीवाणुनाशक लगाएं; रोगमुक्त बीज उपयोग करें।"
    },
    "Tomato___Early_blight": {
        "crop": "टमाटर", "disease": "अगेती झुलसा रोग",
        "symptoms": "निचली पत्तियों पर संकेंद्रित छल्लों वाले भूरे धब्बे।",
        "treatment": "क्लोरोथेलोनिल या मैंकोजेब लगाएं; संक्रमित अवशेष हटाएं।"
    },
    "Tomato___Late_blight": {
        "crop": "टमाटर", "disease": "पिछेती झुलसा रोग",
        "symptoms": "पानी से भीगे घाव; आर्द्र परिस्थितियों में सफेद रोएं।",
        "treatment": "रोकथाम के लिए फफूंदनाशक लगाएं; संक्रमित पौधे तुरंत नष्ट करें।"
    },
    "Tomato___Leaf_Mold": {
        "crop": "टमाटर", "disease": "पत्ती फफूंद रोग",
        "symptoms": "ऊपरी पत्ती पर पीले धब्बे; नीचे जैतूनी-धूसर फफूंद।",
        "treatment": "वेंटिलेशन सुधारें; क्लोरोथेलोनिल लगाएं।"
    },
    "Tomato___Septoria_leaf_spot": {
        "crop": "टमाटर", "disease": "सेप्टोरिया पत्ती धब्बा रोग",
        "symptoms": "निचली पत्तियों पर काले किनारों वाले छोटे गोल धब्बे।",
        "treatment": "फफूंदनाशक लगाएं; संक्रमित पत्तियाँ हटाएं।"
    },
    "Tomato___Spider_mites Two-spotted_spider_mite": {
        "crop": "टमाटर", "disease": "मकड़ी घुन",
        "symptoms": "पत्तियों पर पीले बिंदु; महीन जाले; पत्ती कांस्य रंग।",
        "treatment": "कीटनाशक साबुन या नीम का तेल लगाएं।"
    },
    "Tomato___Target_Spot": {
        "crop": "टमाटर", "disease": "लक्ष्य धब्बा रोग",
        "symptoms": "पत्तियों और फल पर संकेंद्रित छल्लों वाले भूरे धब्बे।",
        "treatment": "फफूंदनाशक लगाएं; संक्रमित अवशेष हटाएं।"
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "crop": "टमाटर", "disease": "टमाटर पीली पत्ती कुंचन विषाणु",
        "symptoms": "पीली मुड़ी पत्तियाँ; बौना विकास; कम फल।",
        "treatment": "सफेद मक्खी नियंत्रण करें; प्रतिरोधी किस्में उगाएं।"
    },
    "Tomato___Tomato_mosaic_virus": {
        "crop": "टमाटर", "disease": "टमाटर मोज़ेक विषाणु",
        "symptoms": "धब्बेदार हरी-पीली पत्तियाँ; विकृत वृद्धि।",
        "treatment": "विषाणु मुक्त बीज उपयोग करें; माहू नियंत्रण करें।"
    },
    "Tomato___healthy": {
        "crop": "टमाटर", "disease": "स्वस्थ",
        "symptoms": "कोई रोग नहीं।",
        "treatment": "नियमित निगरानी जारी रखें।"
    },
}
