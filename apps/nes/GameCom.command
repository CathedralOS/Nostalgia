#!/bin/sh
# Start the same desktop workspace as ./gamecom with no arguments.
set -eu
cd "$(dirname "$0")"
exec ./gamecom
