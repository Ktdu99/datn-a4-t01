#!/usr/bin/env bash

set -Eeuo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$ROOT"

source "$ROOT/reproducibility/versions.sh"

trap 'echo "[ERROR] Installation failed at line $LINENO"' ERR

echo "=================================================="
echo " FIFO IP - AUTOMATIC EDA ENVIRONMENT SETUP"
echo "=================================================="

echo "OpenLane: $FIFO_OPENLANE_COMMIT"
echo "PDK: $FIFO_PDK_COMMIT"
echo "Image: $FIFO_IMAGE"

echo
echo "STEP 1 - CHECK SYSTEM"

if [[ "$(id -u)" -eq 0 ]]; then
    echo "[ERROR] Run as a normal Ubuntu user."
    exit 1
fi

if [[ "$(uname -m)" != "x86_64" ]]; then
    echo "[ERROR] Reference image requires amd64."
    exit 1
fi

for tool in git python3 docker iverilog vvp
do
    if command -v "$tool" >/dev/null 2>&1; then
        echo "[OK] $tool"
    else
        echo "[ERROR] Missing tool: $tool"
        echo "Run bash fifo.sh install and check Docker."
        exit 1
    fi
done

echo
echo "STEP 2 - CHECK DOCKER ENGINE"

if ! docker info >/dev/null 2>&1; then
    echo "[ERROR] Docker Engine is unavailable."
    echo "Check Docker Desktop or Docker Engine."
    echo "Check WSL integration when using Windows."
    exit 1
fi

docker --version

echo "DOCKER_ENGINE_PASS"

echo
echo "STEP 3 - PREPARE OPENLANE"

if [[ -e "$OPENLANE_ROOT" ]]; then

    echo "Existing OpenLane directory detected."

    if [[ ! -d "$OPENLANE_ROOT/.git" ]]; then
        echo "[ERROR] Existing directory is not a Git repository."
        echo "$OPENLANE_ROOT"
        exit 1
    fi

    CURRENT_COMMIT="$(
        git -C "$OPENLANE_ROOT" rev-parse HEAD
    )"

    if [[ "$CURRENT_COMMIT" != "$FIFO_OPENLANE_COMMIT" ]]; then
        echo "[ERROR] OpenLane version mismatch."
        echo "Expected: $FIFO_OPENLANE_COMMIT"
        echo "Actual  : $CURRENT_COMMIT"
        echo "Existing installation has been preserved."
        exit 1
    fi

    echo "[OK] Existing OpenLane version matched."

else

    echo "Downloading OpenLane..."

    mkdir -p "$(dirname "$OPENLANE_ROOT")"

    TEMP_DIR="$(
        mktemp -d "$(dirname "$OPENLANE_ROOT")/fifo-openlane-XXXXXXXX"
    )"

    git clone \
        https://github.com/The-OpenROAD-Project/OpenLane.git \
        "$TEMP_DIR/OpenLane"

    git -C "$TEMP_DIR/OpenLane" checkout \
        --detach "$FIFO_OPENLANE_COMMIT"

    mv "$TEMP_DIR/OpenLane" "$OPENLANE_ROOT"

    rmdir "$TEMP_DIR"

fi

if [[ ! -x "$OPENLANE_ROOT/flow.tcl" ]]; then
    echo "[ERROR] OpenLane flow.tcl unavailable."
    exit 1
fi

echo "OPENLANE_INSTALLATION_PASS"

echo
echo "STEP 4 - PREPARE DOCKER IMAGE"

if docker image inspect "$FIFO_IMAGE" >/dev/null 2>&1; then

    echo "[OK] Docker image already exists."

else

    echo "Downloading reference Docker image..."

    docker pull "$FIFO_IMAGE"

fi

ACTUAL_IMAGE_ID="$(
    docker image inspect \
        --format '{{.Id}}' "$FIFO_IMAGE"
)"

echo "Expected: $FIFO_IMAGE_ID"
echo "Actual  : $ACTUAL_IMAGE_ID"

if [[ "$ACTUAL_IMAGE_ID" != "$FIFO_IMAGE_ID" ]]; then
    echo "[ERROR] Docker image ID mismatch."
    exit 1
fi

echo "DOCKER_IMAGE_INSTALLATION_PASS"

echo
echo "STEP 5 - PREPARE SKY130A PDK"

mkdir -p "$FIFO_TOOLS"

if [[ -d "$FIFO_PDK" ]]; then

    echo "Existing SKY130A PDK detected."

    REAL_PDK="$(readlink -f "$FIFO_PDK")"

    CURRENT_PDK="$(basename "$(dirname "$REAL_PDK")")"

    echo "Expected: $FIFO_PDK_COMMIT"
    echo "Actual  : $CURRENT_PDK"

    if [[ "$CURRENT_PDK" != "$FIFO_PDK_COMMIT" ]]; then
        echo "[ERROR] Existing PDK revision mismatch."
        echo "Existing PDK has been preserved."
        exit 1
    fi

    echo "[OK] Existing PDK version matched."
    echo "Ciel download is not required."

else

    echo "Preparing Python virtual environment..."

    python3 -m venv "$FIFO_TOOLS/venv"

    echo "Installing Ciel..."

    "$FIFO_TOOLS/venv/bin/python" \
        -m pip install "ciel==$FIFO_CIEL_VERSION"

    CIEL="$FIFO_TOOLS/venv/bin/ciel"

    "$CIEL" --version

    mkdir -p "$PDK_ROOT"

    export PDK_ROOT

    echo "Downloading SKY130A PDK..."

    "$CIEL" enable \
        --pdk-family sky130 \
        "$FIFO_PDK_COMMIT"

fi

if [[ ! -d "$FIFO_PDK" ]]; then
    echo "[ERROR] SKY130A installation failed."
    exit 1
fi

echo "SKY130A_INSTALLATION_PASS"

echo
echo "STEP 6 - VERIFY CONTAINER TOOLS"

docker run --rm \
    --user "$(id -u):$(id -g)" \
    -e HOME=/tmp \
    --mount "type=bind,source=$OPENLANE_ROOT,target=/openlane,readonly" \
    --mount "type=bind,source=$PDK_ROOT,target=$PDK_ROOT,readonly" \
    -e "PDK_ROOT=$PDK_ROOT" \
    --entrypoint bash \
    "$FIFO_IMAGE" \
    -lc '
        set -e
        test -x /openlane/flow.tcl
        test -s "$PDK_ROOT/sky130A/libs.tech/openlane/config.tcl"
        command -v yosys
        command -v openroad
        yosys -V
        openroad -version
    '

echo "CONTAINER_TOOLS_PASS"

echo
echo "STEP 7 - FINAL ENVIRONMENT VALIDATION"

bash "$ROOT/reproducibility/check_environment.sh"

echo
echo "=================================================="
echo "EDA_SETUP_PASS"
echo "ENV_READY"
echo "=================================================="

echo "Next command: bash fifo.sh full"
