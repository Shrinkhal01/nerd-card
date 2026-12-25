#!/bin/bash
# Makes the command "nerd" work in every terminal. It only creates one link.
cd "$(dirname "$0")" || exit 1

BIN="$HOME/.local/bin"
mkdir -p "$BIN"
chmod +x nerd.py
ln -sfn "$PWD/nerd.py" "$BIN/nerd"
echo "Linked: $BIN/nerd"

case ":$PATH:" in
  *":$BIN:"*) ;;
  *)
    echo "Your terminal does not look into $BIN yet. Add this line to ~/.zshrc (on Ubuntu ~/.bashrc):"
    echo '  export PATH="$HOME/.local/bin:$PATH"'
    ;;
esac

echo "Ready. Type:  nerd"
