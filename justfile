# Serve lecture pages. Open in a browser:
#   http://127.0.0.1:8765/clustering-lecture.html
#   http://127.0.0.1:8765/rgb-clustering.html

[unix]
run port="8765":
    python3 -m http.server {{port}}

[windows]
run port="8765":
    python -m http.server {{port}}

# RGB image clustering (input, RGB space, output). Same server; open rgb-clustering.html

[unix]
rgb port="8765":
    python3 -m http.server {{port}}

[windows]
rgb port="8765":
    python -m http.server {{port}}
