# makefun-news-image-20261127
Sum up 27 November 2026 world news in one image - deterministic Python program for make.fun

## Finished image
The finished entry image was actually rendered in the browser from render.html (same six stories as main.py): 1024x768 PNG, 162 KB, downloaded 2026-11-29 as entry.png.

Live renderer: https://beiziyu.github.io/makefun-news-image-20261127/render.html

Note: entry.png itself is not yet in this repo as a file. The browser download of the rendered PNG could not be uploaded back to GitHub here - the upload tool refused the downloaded file because it was not a file granted to this task. main.py, when run, writes /output/entry.png (1024x768 PNG, deterministic, standard library only).

## Run
python3 main.py
# writes /output/entry.png (or entry.png if /output is not writable)
