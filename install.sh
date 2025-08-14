#!/usr/bin/env bash
set -euo pipefail

PKG_NAME="freeknotes"
INSTALL_PARENT="$HOME/.local/share"   # parent dir on sys.path
BIN_DIR="$HOME/.local/bin"
WRAPPER="$BIN_DIR/${PKG_NAME}"

mkdir -p "$INSTALL_PARENT" "$BIN_DIR"

# Remove any previous nested installs that could shadow imports
rm -rf "$INSTALL_PARENT/${PKG_NAME}"

# Copy the package directory into the parent (results in ~/.local/share/freeknotes)
cp -r "$(dirname "$0")/${PKG_NAME}" "$INSTALL_PARENT/"

# Create wrapper that executes the module cleanly
cat > "$WRAPPER" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
PYTHONPATH="$HOME/.local/share" exec python3 -m freeknotes.freeknotes "$@"
EOF

chmod +x "$WRAPPER"

echo "[+] Installed CLI to: $WRAPPER"
echo "[+] Package location: $INSTALL_PARENT/${PKG_NAME}"
echo "[i] Ensure ~/.local/bin is in PATH, then run: freeknotes"
