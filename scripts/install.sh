#!/usr/bin/env bash

set -euo pipefail

REPO="acampove/aibox"
INSTALL_ROOT="${XDG_DATA_HOME:-$HOME/.local/share}/aibox"
BIN_DIR="${XDG_BIN_HOME:-$HOME/.local/bin}"


check_dependencies() {
    for cmd in curl tar pixi; do
        if ! command -v "$cmd" >/dev/null 2>&1; then
            echo "Error: $cmd is required." >&2
            exit 1
        fi
    done
}


get_latest_release() {
    curl -fsSL "https://api.github.com/repos/$REPO/releases/latest" |
        sed -nE 's/^[[:space:]]*"tag_name":[[:space:]]*"([^"]+)".*/\1/p' |
        head -n 1
}


install_release() {
    local tag="$1"
    local release_dir="$INSTALL_ROOT/releases/$tag"

    if [[ -d "$release_dir" ]]; then
        echo "AIBOX $tag is already installed."
        return
    fi

    local tmp_dir
    tmp_dir="$(mktemp -d)"

    echo "Downloading AIBOX $tag..."

    curl -fsSL \
        "https://github.com/$REPO/archive/refs/tags/$tag.tar.gz" |
        tar -xz --strip-components=1 -C "$tmp_dir"

    mkdir -p "$INSTALL_ROOT/releases"
    mv "$tmp_dir" "$release_dir"

    echo "Installing Pixi environment..."

    if ! pixi install --manifest-path "$release_dir/pixi.toml"; then
        rm -rf "$release_dir"
        echo "Error: Pixi installation failed." >&2
        exit 1
    fi
}


create_launcher() {
    mkdir -p "$BIN_DIR"

    ln -sfn "releases/$1" "$INSTALL_ROOT/current"

    cat > "$BIN_DIR/aibox" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail

AIBOX_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/aibox/current"

cd "$AIBOX_DIR"
exec pixi run aibox "$@"
EOF

    chmod +x "$BIN_DIR/aibox"
}


main() {
    check_dependencies

    local tag
    tag="$(get_latest_release)"

    if [[ -z "$tag" ]]; then
        echo "Error: could not find latest release." >&2
        exit 1
    fi

    install_release "$tag"
    create_launcher "$tag"

    echo "AIBOX $tag installed successfully."

    if [[ ":$PATH:" != *":$BIN_DIR:"* ]]; then
        echo "Add $BIN_DIR to your PATH."
    fi
}

main "$@"
