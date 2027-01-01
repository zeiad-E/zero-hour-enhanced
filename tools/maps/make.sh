# builds all maps (or the named themes) and packs them for testing
cd "$(dirname "$0")"; python themes.py out 2>&1 | grep -v supplies | cut -c1-330
for n in "Green Valley" "Dry Hills" "Lava Fields" Swamp "War Zone" Snow; do python testmap.py "ZH $n" 12 >/dev/null & done; wait
