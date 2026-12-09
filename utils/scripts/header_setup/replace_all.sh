#!/bin/bash


#
# SCRIPT CONSTANTS
#
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../../.." && pwd)"
INSPECTED_DIRS="RVE_mesher/ RVE_solver/ utils/prep"
PYTHON_FILES=(
  RVEtool.py
  RVEdoe.py
  RVE_gen/src/RVEgen.py
  workflows/workflow1/workflow_doe_micro.py
)

#
# HELPER METHODS
#

change_headers() {
  # Add bash headers	
  ####find . -name "*.sh" -exec "${SCRIPT_DIR}/replace_header.sh" {} bash \;

  # Add python headers
  ##find . -name "*.py" -exec "${SCRIPT_DIR}/replace_header.sh" {} python \;
  find . -type f -name "*.py" -print -exec "${SCRIPT_DIR}/replace_header.sh" {} python \;
}


#
# MAIN METHOD
#

main() {
  echo "[INFO] Updating headers..."

  for inspect_dir in ${INSPECTED_DIRS}; do
    echo "[INFO] Updating headers on ${inspect_dir}..."
    cd "${REPO_ROOT}/${inspect_dir}" || exit 1
    change_headers
    cd "${SCRIPT_DIR}" || exit 1
    echo "[INFO] Headers updated on ${inspect_dir}"
  done

  for python_file in "${PYTHON_FILES[@]}"; do
    echo "[INFO] Updating header on ${python_file}..."
    "${SCRIPT_DIR}/replace_header.sh" "${REPO_ROOT}/${python_file}" python || return 1
  done

  echo "DONE"
}


#
# ENTRY POINT
#

main
