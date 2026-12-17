# AI golf caddy

A phone web app (installable PWA) for **Babe Zaharias Golf Course, Port Arthur, TX**:

- **Hole map** on real LiDAR terrain (hillshade, ponds, tree canopy, course boundary) with live GPS.
- **Caddy's call**: Monte Carlo over 12 clubs × 49 aim lines × 160 shots from your own dispersion, scored on the terrain against a strokes-gained baseline. Wind and tee boxes.
- **Shot logging** builds your real per-club pattern (distance, miss, spread).
- **Green reader**: each green's surface from LiDAR, rolled with putt physics at your stimp to give aim point, break, uphill/downhill and plays-like distance.

## Data
- Course boundary: OpenStreetMap (via Overture Maps 2026-12-16 release).
- Elevation: USGS 3DEP point cloud `TX_Jefferson_2006` (ground returns), gridded to 1 m (`dem.png`: elevation cm + 2000 packed into R·256+G).
- `lie.png`: R = 0 grass, 1 water, 2 trees, 3 green/tee pad, 4 out of bounds; G = pad id. Greens are raised flat pads found in the relief.
- Holes aren't mapped in OSM, so you pick each hole's green once in the app; it's saved.

## Run it on your phone
GPS needs a real https page (it is blocked inside the Claude artifact preview). Serve this folder with GitHub Pages (Settings → Pages → Deploy from branch `main` / root), open the URL on your phone, then Share → Add to Home Screen.

`tools/fetch_lidar.py` downloads the course's LiDAR points from the public USGS bucket on AWS.
