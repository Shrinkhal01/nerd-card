#!/bin/bash
# Puts the NERD card on the Mac desktop. It only creates one link for Übersicht.
cd "$(dirname "$0")" || exit 1

APPS="${APPS:-/Applications}"
WIDGETS="$HOME/Library/Application Support/Übersicht/widgets"

if ! ls "$APPS" | grep -qi "bersicht"; then
  echo "Übersicht is not installed. Get it with:  brew install --cask ubersicht"
  exit 1
fi

mkdir -p "$WIDGETS"
ln -sfn "$PWD/ubersicht/nerd-card.widget" "$WIDGETS/nerd-card.widget"
echo "The card is linked."

# Usage Pulse sits in the same place on the desktop.
if [ -L "$WIDGETS/usage-pulse.widget" ]; then
  echo
  echo "Usage Pulse is in the same place. Hide it?"
  echo "This removes only its link. The project stays, but it stops counting."
  read -r -p "[y] hide it   [n] keep both, I will move one > " key
  if [ "$key" = "y" ]; then
    rm "$WIDGETS/usage-pulse.widget"
    echo "Usage Pulse is hidden. To bring it back, run its own install.sh."
  fi
fi

echo
echo "If you do not see the card: Übersicht icon in the menu bar, then Refresh All Widgets"
