# Sample data script for HerDeen
# Usage: python manage.py shell < Backend/sample_data.py

from core.models import DailyQuote

# Clear existing quotes
DailyQuote.objects.all().delete()

quotes_data = [
    # Normal Mode Quotes
    {
        "text": "Indeed, with hardship comes ease.",
        "reference": "Quran 94:5",
        "type": "NORMAL"
    },
    {
        "text": "So remember Me; I will remember you.",
        "reference": "Quran 2:152",
        "type": "NORMAL"
    },
    {
        "text": "If you are grateful, I will surely increase you in favor.",
        "reference": "Quran 14:7",
        "type": "NORMAL"
    },
    {
        "text": "Do not lose hope, nor be sad.",
        "reference": "Quran 3:139",
        "type": "NORMAL"
    },
    {
        "text": "The strong person is not the one who overcomes people by strength, but the one who controls themselves while in anger.",
        "reference": "Hadith - Ahmad",
        "type": "NORMAL"
    },
    {
        "text": "Knowledge is the life of the soul.",
        "reference": "Islamic Teaching",
        "type": "NORMAL"
    },
    {
        "text": "Be patient over what they say and glorify the praises of your Lord before sunrise and sunset.",
        "reference": "Quran 20:130",
        "type": "NORMAL"
    },
    {
        "text": "Every soul shall taste death.",
        "reference": "Quran 3:185",
        "type": "NORMAL"
    },
    {
        "text": "Verily, with hardship comes ease. Verily, with hardship comes ease.",
        "reference": "Quran 94:5-6",
        "type": "NORMAL"
    },
    {
        "text": "Do not despair of the mercy of Allah.",
        "reference": "Quran 39:53",
        "type": "NORMAL"
    },
    # Period Mode Quotes
    {
        "text": "Your body is a trust from Allah. Be gentle with yourself.",
        "reference": "Islamic Teaching",
        "type": "PERIOD"
    },
    {
        "text": "Allah knows what burdens lie upon women.",
        "reference": "Islamic Wisdom",
        "type": "PERIOD"
    },
    {
        "text": "Be kind to yourself. This too shall pass.",
        "reference": "Islamic Teaching",
        "type": "PERIOD"
    },
    {
        "text": "In your weakness, find strength through connection with Allah.",
        "reference": "Islamic Wisdom",
        "type": "PERIOD"
    },
    {
        "text": "Your heart and mind are precious. Rest well.",
        "reference": "Islamic Teaching",
        "type": "PERIOD"
    },
    {
        "text": "Allah created you perfect. Honor your body's cycles.",
        "reference": "Islamic Wisdom",
        "type": "PERIOD"
    },
    {
        "text": "Take time to nurture your soul during this season.",
        "reference": "Islamic Teaching",
        "type": "PERIOD"
    },
    {
        "text": "In this time of physical change, strengthen your spiritual anchors.",
        "reference": "Islamic Wisdom",
        "type": "PERIOD"
    },
    {
        "text": "Be patient with yourself. This phase brings its own wisdom.",
        "reference": "Islamic Teaching",
        "type": "PERIOD"
    },
    {
        "text": "Allah chose you as a woman. Your experiences are valid and beautiful.",
        "reference": "Islamic Wisdom",
        "type": "PERIOD"
    },
]

for quote_data in quotes_data:
    DailyQuote.objects.create(**quote_data)

print(f"✓ Created {len(quotes_data)} quotes")
print(f"  - {DailyQuote.objects.filter(type='NORMAL').count()} Normal mode quotes")
print(f"  - {DailyQuote.objects.filter(type='PERIOD').count()} Period mode quotes")
