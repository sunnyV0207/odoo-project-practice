#!/usr/bin/env bash
# Install every addon of the repo in a clean database and run its tests.
# Odoo exits with 0 even when tests fail, so the log is read here.
set -uo pipefail
. .nmt-ci/config.env
ODOO_DIR="${ODOO_DIR:-/opt/odoo}"
ADDONS=""
TAGS=""
for d in */; do
  d="${d%/}"
  if [ -f "$d/__manifest__.py" ]; then
    ADDONS="${ADDONS:+$ADDONS,}$d"
    TAGS="${TAGS:+$TAGS,}/$d"
  fi
done
[ -n "$ADDONS" ] || { echo "no addon found"; exit 1; }
echo "Addons: $ADDONS"
python "$ODOO_DIR/odoo-bin" \
  --addons-path="$ODOO_DIR/addons,$GITHUB_WORKSPACE" \
  --db_host=localhost --db_user=odoo --db_password=odoo \
  -d ci_db -i "$ADDONS" --test-enable --test-tags "$TAGS" \
  --stop-after-init 2>&1 | tee odoo_test.log
if grep -Eq "FAIL:|ERROR:|CRITICAL|Traceback" odoo_test.log; then
  echo "Odoo tests FAILED"; exit 1
fi
echo "Odoo tests PASSED"
