#!/usr/bin/env bash

# A4-T01 - FIFO IP
# Reference environment configuration

export FIFO_PROJECT_NAME="A4-T01"

export FIFO_PDK_NAME="sky130A"

export FIFO_LIBRARY="sky130_fd_sc_hd"

export FIFO_OPENLANE_COMMIT="ff5509f65b17bfa4068d5336495ab1718987ff69"

export FIFO_PDK_COMMIT="0fe599b2afb6708d281543108caf8310912f54af"

export FIFO_IMAGE="ghcr.io/the-openroad-project/openlane:${FIFO_OPENLANE_COMMIT}-amd64"

export FIFO_IMAGE_ID="sha256:832662c878405772fdb759a11daf21c32fd50072be6b6f4305ca377b4650779a"

export FIFO_CIEL_VERSION="2.5.0"

export FIFO_DATA_WIDTH=8

export FIFO_DEPTH=16

export FIFO_CLOCK_PERIOD=20

export FIFO_CLOCK_FREQUENCY=50

export FIFO_SYNTH_STRATEGY="AREA 0"

export OPENLANE_ROOT="${OPENLANE_ROOT:-$HOME/OpenLane}"

export PDK_ROOT="${PDK_ROOT:-$HOME/.ciel}"

export FIFO_PDK="$PDK_ROOT/$FIFO_PDK_NAME"

export FIFO_TOOLS="$HOME/fifo-a4-t01-tools"
