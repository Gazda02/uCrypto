# uCrypto

uCrypto is a hobby (personal) desktop application for creating **encrypted vaults** stored as **JSON files**.  
A vault contains entries related to passwords and accompanying notes. Vault files are encrypted on disk.

## Tech stack

- **Python 3.13**
- **PySide 6.10** (Qt / GUI)
- **pip + venv** (development environment)
- **pytest** (tests)

## What it’s for

- Keeping password-related entries and notes in locally stored vault files.
- Encrypting the vault file itself so that the JSON content is not readable without the master password.

## Features (current)

- Create, open, and edit:
  - vaults
  - entries inside vaults
- Vault storage format: **JSON**
- Vault location: saved in a **user-selected directory**
- File encryption:
  - **AES-256** encryption of the vault file
  - encryption key derived from a master password using **Argon2id**
- App settings:
  - theme switching (Light / Dark / High Contrast) without restart (stored via `QSettings`)

## Planned features (target direction)

The long-term goal is for uCrypto to become a “Swiss army knife” for practical, everyday cryptography tasks, including:

- Strong password generation
- Asymmetric key generation (e.g., SSH keys)
- Easy checksum verification for downloaded files

## Getting started (development)

### Requirements

- Python **3.13**
- A Windows environment (current target platform)

### Setup

1. Create and activate a virtual environment.
2. Install dependencies.
3. Run the app.

> The current entrypoint is:
> - `python main.py` (development setup)

## Platform support

- **Current:** Windows
- **Planned:** cross-platform support (Windows / Linux / macOS)

## Notes

> [!NOTE]
> Packaging/installer is planned; the project currently runs in a development setup.

> [!NOTE]
> Screenshots and license information are not included yet.

> [!IMPORTANT]
> The current version is still under active development and is not feature-complete. Bugs and breaking changes may occur.
