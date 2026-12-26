# ☁️ CloudChecker v4.0

<p align="center">
  <img alt="Version 4.0.0" src="https://img.shields.io/badge/version-4.0.0-0A84FF?style=for-the-badge" />
  <img alt="Python 3.10+" src="https://img.shields.io/badge/python-3.10%2B-30D158?style=for-the-badge" />
  <img alt="Async aiohttp" src="https://img.shields.io/badge/async-aiohttp-FF9F0A?style=for-the-badge" />
  <img alt="Windows, macOS, Linux" src="https://img.shields.io/badge/platform-windows%20%7C%20macos%20%7C%20linux-98989D?style=for-the-badge" />
</p>

<p align="center">
  <b>Tokenless Discord username checker. Async. Guided. Clean.</b>
</p>

---

## ✨ What is this?

CloudChecker checks whether Discord usernames are available, using async I/O, optional proxies, and a `rich`-powered terminal UI. **No Discord token or password needed.**

- **Async engine** built on `aiohttp`, with retries, backoff, and a circuit breaker
- **Guided wizard** with four short steps
- **Username generator** for random names of 2 to 5 characters, or bring your own list
- **Live dashboard** with progress, request rate, and recent hits
- **Webhook notifications**, sent in batches (optional)
- **Offline unit tests** that never contact Discord

![CloudChecker live dashboard with sample data](assets/dashboard.svg)

<p align="center"><sub>Dashboard rendered with sample data.</sub></p>

> [!NOTE]
> This project is not affiliated with or endorsed by Discord. An "available" result does not guarantee that a username can be registered. Follow Discord's terms and rate limits.

---

## 🚀 Quick Start

### Prerequisites

Install **Python 3.10+** from [python.org/downloads](https://www.python.org/downloads/).

> ⚠️ On Windows, check **"Add Python to PATH"** during installation.

### One-command launch

```bash
git clone https://github.com/qyakka/CloudChecker-Discord.git
cd CloudChecker-Discord
```

| System        | Command                                  |
|---------------|------------------------------------------|
| Windows       | `.\start.cmd` (or double-click the file) |
| macOS / Linux | `./run.sh`                               |

The launcher creates `.venv`, installs the dependencies, and opens the wizard.

### Manual setup

```bash
# Create a virtual environment
python3 -m venv .venv          # macOS / Linux
python -m venv .venv           # Windows

# Activate it
source .venv/bin/activate      # macOS / Linux
.venv\Scripts\activate         # Windows

# Install dependencies and run
python -m pip install -r requirements.txt
python checker.py
```

---

## 🔧 The Wizard

```text
 Step 1  ● Proxies    file, paste, scrape, or none
 Step 2  ○ Usernames  (f)ile or (g)enerate
 Step 3  ○ Speed      workers + timeout
 Step 4  ○ Webhook    optional Discord notifications
```

### Command-line options

| Option              | What it does                                     |
|---------------------|--------------------------------------------------|
| `-n`, `--no-wizard` | Reuse the saved configuration and input files    |
| `-d`, `--debug`     | Print request and error diagnostics              |
| `--version`         | Show the installed version                       |
| `-h`, `--help`      | Show help                                        |

Both launchers pass these options through, for example `./run.sh --no-wizard`.

---

## 🌐 Proxy Modes

| Mode            | Setup               | Notes                                          |
|-----------------|---------------------|------------------------------------------------|
| 🟢 Your proxies | file or paste       | Most reliable                                  |
| 🟡 Free scrape  | choose `s`          | Public lists, deduplicated; most entries fail  |
| 🔴 Proxyless    | choose `n`          | One worker with a delay between requests       |

Accepted formats:

```text
host:port
http://host:port
http://username:password@host:port
```

> ⚠️ Public proxies are run by unknown parties. Do not send sensitive traffic through them.

---

## 📂 Input and Output

| File                       | Purpose                                                   |
|----------------------------|-----------------------------------------------------------|
| `data/names_to_check.txt`  | Usernames to check: UTF-8, one per line                   |
| `data/proxies.txt`         | Your proxies, one per line                                |
| `data/config.json`         | Saved settings, including the webhook URL                 |
| `results/hits.txt`         | Available usernames; new hits are appended                |

The generator creates up to 50,000 names and **overwrites** `data/names_to_check.txt`. Copy your own list elsewhere first.

---

## 🆚 v3.1 vs v4.0

| Feature               | Original v3.1          | This edition (v4.0)                       |
|-----------------------|------------------------|-------------------------------------------|
| Windows launcher      | no                     | `start.cmd` with automatic setup          |
| macOS/Linux launcher  | needs an existing venv | `run.sh` with automatic setup             |
| Dependencies          | installed by hand      | version ranges in `requirements.txt`      |
| Unit tests            | no                     | offline test suite                        |
| `--no-wizard`         | default names file     | remembers the last names file             |
| Dashboard             | shows "active"         | shows the configured worker count         |
| Example configuration | no                     | `data/config.example.json`                |

---

## 🔒 Privacy

Your configuration, proxies, username lists, results, and logs stay on your machine and are excluded by `.gitignore`.

A webhook URL is a secret: anyone who has it can post to your channel. If it leaks, delete or regenerate it in Discord.

---

## 🧪 Tests

```bash
python -m unittest discover -s tests -v
```

---

## 🩺 Troubleshooting

| Problem                     | Try this                                                             |
|-----------------------------|----------------------------------------------------------------------|
| Frequent HTTP 429 responses | Use fewer workers and a longer delay                                 |
| Proxy failures              | Check the protocol, address, port, and credentials                   |
| No usernames loaded         | Use a non-empty UTF-8 file with one name per line, or the generator  |
| Import errors               | Activate `.venv` and reinstall `requirements.txt`                    |
| Unexpected API responses    | Discord may have changed the endpoint; do not rely on the results    |

---

## 📁 Project Structure

```text
checker.py       entry point and worker runner
config.py        settings, validation, statistics
wizard.py        interactive setup, generator, proxy scraper
proxy.py         proxy formatting, rotation, cooldowns
engine.py        Discord checks, circuit breaker, webhooks
ui.py            live dashboard and summaries
start.cmd        Windows launcher
run.sh           macOS / Linux launcher
tests/           offline unit tests
```

---

## 🙏 Credits

Based on [DiscordUsernameChecker](https://github.com/Cloudzik1337/DiscordUsernameChecker) by [Cloudzik1337](https://github.com/Cloudzik1337). This is a separate repository, not a GitHub fork.
