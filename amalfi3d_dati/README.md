# Amalfi e torrente Canneto in 3D

Pagina web (MapLibre GL JS) con il terreno 3D dei territori di Amalfi e Scala, ortofoto Esri World Imagery
e i limiti del bacino del torrente Canneto.

- `../amalfi3d.html` – la pagina
- `terrain/{z}/{x}/{y}.png` – tile di elevazione (codifica Terrain-RGB) z10–16, dal DTM LiDAR 1×1 m e 2×2 m
  (Geoportale Nazionale, MASE) unito a 2 m; i vuoti ai bordi nord e ovest sono riempiti con AWS Terrain Tiles (~30 m)
- `data/canneto.geojson` – limite del bacino (delimitazione automatica D8 con chiusura alla foce di Amalfi, 7,84 km²)
- `data/reticolo.geojson` – reticolo idrografico estratto dal DTM (area drenata > 0,08 km²) nel bacino del Canneto e nel comune di Amalfi
- `data/amalfi_confine.geojson` – confine comunale di Amalfi (OpenStreetMap, relazione 40641, via Overture Maps, ODbL)

La pagina va servita via http (GitHub Pages o `python3 -m http.server`): aperta come file locale il browser blocca il caricamento delle tile.
