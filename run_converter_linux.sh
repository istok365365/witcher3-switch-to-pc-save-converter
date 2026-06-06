#!/bin/sh

cd "$(dirname "$0")" || exit 1

echo "Witcher 3 Switch to PC Save Converter"
echo "====================================="
echo

mkdir -p input output

if ! find input -maxdepth 1 -name "*.sav" -type f | grep -q .; then
    echo "No .sav files were found in the input folder."
    echo
    echo "Put your JKSV-exported Witcher 3 files into:"
    echo "$(pwd)/input"
    echo
    echo "Then run this file again."
    echo
    exit 1
fi

if command -v python3 >/dev/null 2>&1; then
    PYTHON_CMD="python3"
elif command -v python >/dev/null 2>&1; then
    PYTHON_CMD="python"
else
    echo "Python 3 was not found."
    echo
    echo "Install Python 3 with your package manager."
    echo
    exit 1
fi

$PYTHON_CMD convert_witcher3_switch_to_pc.py
EXIT_CODE=$?

echo
if [ "$EXIT_CODE" -eq 0 ]; then
    echo "Done. Converted files are in:"
    echo "$(pwd)/output"
else
    echo "Conversion failed. Read the messages above for details."
fi
exit "$EXIT_CODE"
