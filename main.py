import os

TEXT = """Locks verbatim;change only {}.
FACE: Mara Voss,34,oval,sharp jaw,2cm left-cheek scar,left eye green/right amber,mole under right eye,black bob+white streak. Never alter age/face/hair/marks.
STYLE: neo-noir comic,bold ink,flat cel shading,halftone grain,palette ONLY teal/mustard/rust/cream.
LIGHT: warm key camera-left 45°,teal fill,hard shadows,rim-light;no daylight/flash.
TEMPLATE: "[FACE],[STYLE],[LIGHT],wearing {outfit},{action} in {place},{close-up/medium/wide},seed {fixed},ref {same image} --no new face,extra colors,photo"
PROOF (locks fixed,slots only): 1){rust trench}{smoking}{rainy alley}{close-up} 2){mustard uniform}{pouring coffee}{midnight diner}{medium} 3){teal jacket}{fixing radio}{night rooftop}{wide}
QC—reject if any fail: Face drift? scar left,eyes unswapped,mole/streak/jaw/age same. Light mismatch? warm key left+teal fill+hard shadow+rim,no daylight. Palette creep? only 4 colors,ink+halftone,no photo/3D/anime."""

assert 1 <= len(TEXT) <= 1000, len(TEXT)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
print(TEXT)
