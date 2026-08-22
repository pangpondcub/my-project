# HomeLab Dashboard

A compact dark HomeLab homepage inspired by Homepage-style dashboards. It shows service links, local icons, a search bar, a calendar, and optional live Proxmox CPU/RAM status in the top bar.

The project is intentionally self-host friendly:

- Static HTML, CSS, and JavaScript
- Editable `config.js` service list
- Local bundled icons in `assets/icons`
- Optional Python API for Proxmox CPU/RAM
- Docker Compose example included
- No private IP addresses or server names are hard-coded

## Preview

Open `index.html` directly for a quick static preview, or run it with Docker Compose.

## Quick Start

1. Copy the example config:

```sh
cp config.example.js config.js
cp .env.example .env
```

2. Edit `config.js` and replace placeholder URLs such as:

```text
https://your-proxmox-host:8006
http://your-uptime-kuma-host:3001
```

3. Start the dashboard:

```sh
docker compose up -d
```

4. Open:

```text
http://localhost:8100
```

## Configuration

Services are configured in `config.js`.

Each service supports:

```js
{
  name: "Proxmox VE",
  description: "Virtualization host",
  url: "https://your-proxmox-host:8006",
  icon: "proxmox.svg",
  badge: "READY",
  stats: [
    { label: "VMS", value: "--" },
    { label: "LXC", value: "--" },
    { label: "CPU", value: "--" }
  ]
}
```

Sections are rendered in the order they appear in `config.js`. The top quick-link area uses the first services from all sections. Change this number with:

```js
quickLinks: 8
```

## Icons

Icons live in:

```text
assets/icons/
```

Use any icon filename from that folder in `config.js`:

```js
icon: "proxmox.svg"
```

You can add your own PNG/SVG files to `assets/icons` and reference them the same way.

## Background

The default background is:

```text
assets/background.svg
```

Replace the file with your own image, or edit `styles.css`:

```css
var(--dashboard-bg, url("./assets/background.svg"))
```

## Optional Proxmox CPU/RAM

The header can show live Proxmox CPU/RAM through `server/api.py`.

Create a Proxmox API token with read-only permissions, then set `.env`:

```env
PVE_URL=https://your-proxmox-host:8006
PVE_NODE=your-node-name
PVE_TOKEN=dashboard@pve!tokenid=replace-with-token-value
ALLOW_ORIGIN=http://localhost:8100
VERIFY_TLS=false
LISTEN_HOST=0.0.0.0
LISTEN_PORT=8110
```

Then set the dashboard endpoint in `config.js`:

```js
statusEndpoint: "http://localhost:8110/status"
```

If you do not want live status, set:

```js
statusEndpoint: ""
```

## Run Without Docker

Serve the static files:

```sh
python3 -m http.server 8100
```

Run the optional Proxmox API:

```sh
export PVE_URL="https://your-proxmox-host:8006"
export PVE_NODE="your-node-name"
export PVE_TOKEN="dashboard@pve!tokenid=replace-with-token-value"
python3 server/api.py
```

## Requirements

- A modern browser
- Docker and Docker Compose, if using `docker-compose.yml`
- Python 3.11 or newer, only if using the optional Proxmox status API

No Python packages are required.

## Security Notes

- Do not put Proxmox tokens in `config.js` or any browser-visible file.
- Keep `.env` private.
- Use a read-only Proxmox token.
- Restrict the status API with a reverse proxy or firewall if it is exposed outside your trusted network.

## License

MIT
