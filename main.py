import os

TEXT = (
    "Midnight Café — Black Opium-inspired EDP, 30.00g batch (20% fragrance)\n"
    "Cosmetic-grade fragrance oils: vanilla 1.80g, black coffee 1.50g, jasmine 0.90g, "
    "orange blossom 0.60g, pear 0.45g, patchouli 0.30g, cedar 0.30g, pink pepper 0.15g "
    "(=6.00g). Perfumer's alcohol: 24.00g.\n"
    "Arc: pear/pink pepper sparkle; orange blossom/jasmine soften the coffee heart; "
    "vanilla/patchouli/cedar warm the dry-down.\n"
    "Mix (0.01g scale): gloves on, ventilated, no flame. In clean glass add patchouli, cedar, vanilla, "
    "coffee, jasmine, orange blossom, pear, then pink pepper; swirl 1 minute. Add alcohol "
    "slowly, cap, shake gently 30 seconds; bottle dark, label date.\n"
    "Macerate sealed in a cool, dark place 14 days, shaking gently daily; then cure "
    "undisturbed 7 days. Test on a blotter first—if alcohol still bites, wait one more week.\n"
    "Safety: obey each supplier's IFRA/skin limit (lowest wins). Patch-test one spray inside "
    "the elbow, wait 24 hours; stop if red/itchy. Avoid eyes, broken skin, children, flames; "
    "never ingest."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

