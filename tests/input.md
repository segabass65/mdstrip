<h1 align="center">
  <img src="assets/icon.png" width="256"><br/>
  Minecraft Pack Environment 📦
</h1>

A development environment and template designed to automate the<!--
--> packaging process for Minecraft resource packs and data packs.

## 🔗 Dependencies

### ❄️ Nix (Recommended)

This repository uses [Nix](https://nixos.org) to provide a consistent<!--
--> development environment via `nix develop` with all the necessary tools.

> [!WARNING]
> Nix is natively supported only on Unix-like operating<!--
--> systems (GNU/Linux and macOS). Windows users<!--
--> can use it via WSL2 (Windows Subsystem for Linux).

### ✍️ Manual Installation (Alternative)
If you prefer not to use Nix, or if you are on a<!--
--> system that doesn't support it, you can install<!--
--> all the required tools manually. You will need:

* [GNU Make](https://ftp.gnu.org/gnu/make/) –<!--
--> For automating the packaging process.
* [minizip-ng](https://github.com/zlib-ng/minizip-ng) –<!--
--> For packaging of zip archives.
* [yq](https://github.com/mikefarah/yq) – For parsing TOML.
<h1 align="center">
  <img src="assets/icon.png" width="256"><br/>
  Minecraft Pack Environment 📦
</h1>

## ⚙️ Configuration

Project metadata and build paths (such as the pack name,<!--
--> version, and source directories) are configured in the<!--
--> [`project.toml`](project.toml) file. The structure of this<!--
--> file is heavily inspired by the Python `pyproject.toml` specification.

<h1>
  <a href="project.toml">project.toml</a>
  <a href="src/">src</a>
  <a href="packs/">packs</a>
</h1>

## 🛠️ Packaging

> [!NOTE]
> 📁 [`src/`](src/) – Contains the source files of the pack.
>
> 📦 [`packs/`](packs/) – Contains final, ready-to-use packs.

1. **Enter the Nix development environment:**
    Open your terminal in the root directory of the<!--
    --> repository and run the command below. This will<!--
    --> automatically download and install all necessary tools:

    ```bash
    nix develop
    ```

2. **Build the pack:**
    Inside the Nix environment, run the following command to package:

    ```bash
    make
    ```

## ⚖️ License & Ownership

This repository is licensed under the [MIT License](LICENSE).

* **The Environment:** This **license applies** strictly to the<!--
--> automation scripts and configurations provided by the author.
* **Your Content:** This **license does not apply** to any<!--
--> resource packs, data packs, textures, or models that you create.<!--
--> Everything you add for your packs belongs entirely to you. You are<!--
--> free to distribute your packs under any license you choose.
