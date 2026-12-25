#!/usr/bin/env bash

set -Eeuo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$ROOT"

echo "=============================================="
echo " FIFO IP - BASIC TOOL INSTALLATION"
echo " Graduation Project A4-T01"
echo "=============================================="

echo
echo "Checking operating system..."

if [[ ! -f /etc/os-release ]]; then
    echo "[ERROR] Cannot identify operating system."
    exit 1
fi

source /etc/os-release

echo "Operating system: $PRETTY_NAME"
echo "Architecture: $(uname -m)"

if [[ "$ID" != "ubuntu" ]]; then
    echo "[ERROR] This installer supports Ubuntu."
    exit 1
fi

if [[ "$(id -u)" -eq 0 ]]; then
    echo "[ERROR] Run as a normal Ubuntu user."
    echo "Do not use sudo bash fifo.sh install"
    exit 1
fi

echo
echo "Checking Internet and package repositories..."

sudo apt-get update

echo
echo "Installing basic dependencies..."

sudo apt-get install -y \
    git \
    curl \
    wget \
    ca-certificates \
    unzip \
    zip \
    tar \
    gzip \
    make \
    build-essential \
    python3 \
    python3-pip \
    python3-venv \
    software-properties-common

echo
echo "Installing RTL simulation tools..."

sudo apt-get install -y \
    iverilog

echo
echo "Checking installed tools..."

ERRORS=0

for tool in git curl wget python3 iverilog vvp \
    sha256sum diff tar gzip
do
    if command -v "$tool" >/dev/null 2>&1; then
        echo "[OK] $tool"
    else
        echo "[MISSING] $tool"
        ERRORS=$((ERRORS + 1))
    fi
done

echo
echo "Installed versions:"

git --version

python3 --version

iverilog -V 2>&1 | sed -n '1p'

vvp -V 2>&1 | sed -n '1p'

echo
echo "=============================================="

if [[ "$ERRORS" -eq 0 ]]; then
    echo "BASIC_TOOLS_INSTALLATION_PASS"
else
    echo "BASIC_TOOLS_INSTALLATION_FAIL"
    echo "Missing tools: $ERRORS"
    exit 1
fi

echo "=============================================="
