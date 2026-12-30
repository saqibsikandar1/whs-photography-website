# WHS Photography & Films

Multi-page site for Wajahearts Photography & Films (Frisco, TX). Layout and motion modelled on houseontheclouds.com; content from wajahearts.com; photos from the client's folders (one project per folder).

Live: https://whs-photography-films.vercel.app

## Pages
- `/` home, `/portfolio` photography stories, `/stories/<slug>` one gallery per story
- `/films`, `/services` (services, process, FAQ), `/about`, `/contact` (inquiry form is emailed to wajahearts@gmail.com through FormSubmit; the address is set in `main.js`)

## Editing
Pages are generated. Edit `tools/content.py` (stories) or `tools/build.py` (layout and copy), then run:

    python3 tools/build.py

Styles in `styles.css`, behaviour in `main.js`. Photos live in `img/p/` (`-sm` = thumbnail of a large photo). `tools/` is not deployed.
Push to `main` and Vercel deploys.
