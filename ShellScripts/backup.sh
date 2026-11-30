#!/bin/bash
# Backup script - Capstone Q2
# Author: Sumit Kumar Yadav
# Date: $(date +%Y-%m-%d)

SOURCE="$HOME/DeveloperPortfolio/Linux"
DEST="$HOME/DeveloperPortfolio/ShellScripts/backup_$(date +%Y%m%d_%H%M%S).tar.gz"

echo "Backing up $SOURCE..."
tar -czf "$DEST" -C "$HOME/DeveloperPortfolio" Linux

if [ -f "$DEST" ]; then
  echo "Backup successful: $DEST"
  ls -lh "$DEST"
else
  echo "Backup failed!"
fi
