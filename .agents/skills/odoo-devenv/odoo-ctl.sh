#!/bin/bash
# odoo-ctl.sh - start/stop helper untuk stack Odoo worktree (Paseo ADE)
# Usage: ./.agents/skills/odoo-devenv/odoo-ctl.sh setup <13|13.0|...|20|20.0>
#        ./.agents/skills/odoo-devenv/odoo-ctl.sh start|stop|down|restart|status|init|reset|logs|dbname
#        ./.agents/skills/odoo-devenv/odoo-ctl.sh install <modules>|upgrade <modules>|update-list
# Jalankan dari root worktree; script memilih konfigurasi worktree aktif.
# DB name otomatis = nama worktree (folder) = nama branch (slug), mis. cmpsup-eos-00013.
set -e
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(git -C "$SCRIPT_DIR" rev-parse --show-toplevel 2>/dev/null)" || {
  echo "ERROR: cannot find the active Git worktree root" >&2
  exit 1
}
cd "$ROOT"

setup_template() {
  local requested="$1" major template_dir file answer
  local -a files=(Dockerfile compose.yaml odoo.conf requirements.txt .env.compose)
  local -a existing=()

  case "$requested" in
    13|13.0) major=13 ;;
    14|14.0) major=14 ;;
    15|15.0) major=15 ;;
    16|16.0) major=16 ;;
    17|17.0) major=17 ;;
    18|18.0) major=18 ;;
    19|19.0) major=19 ;;
    20|20.0) major=20 ;;
    *)
      echo "ERROR: setup supports Odoo versions 13 through 20 (for example: 16 or 16.0)" >&2
      return 1
      ;;
  esac

  template_dir="$SCRIPT_DIR/templates/$major"
  for file in "${files[@]}"; do
    if [ ! -f "$template_dir/$file" ]; then
      echo "ERROR: template file is missing: .agents/skills/odoo-devenv/templates/$major/$file" >&2
      return 1
    fi
  done

  for file in "${files[@]}"; do
    if [ -e "$ROOT/$file" ] || [ -L "$ROOT/$file" ]; then
      if [ ! -f "$ROOT/$file" ] || [ -L "$ROOT/$file" ]; then
        echo "ERROR: refusing to replace non-regular target: $file" >&2
        return 1
      fi
      existing+=("$file")
    fi
  done

  if [ "${#existing[@]}" -gt 0 ]; then
    echo "Files already present in the worktree root:"
    printf '  %s\n' "${existing[@]}"
    if [ ! -t 0 ]; then
      echo "No changes made: setup needs an interactive overwrite confirmation." >&2
      return 1
    fi
    if ! read -r -p 'Overwrite all? [y/N] ' answer; then
      echo "No changes made." >&2
      return 1
    fi
    case "$answer" in
      y|Y|yes|YES|Yes) ;;
      *)
        echo "No changes made."
        return 1
        ;;
    esac
  fi

  temp_dir="$(mktemp -d "$ROOT/.odoo-devenv-setup.XXXXXX")"
  trap 'rm -rf "$temp_dir"' EXIT
  for file in "${files[@]}"; do
    cp "$template_dir/$file" "$temp_dir/$file"
  done
  chmod 600 "$temp_dir/.env.compose"
  for file in "${files[@]}"; do
    mv -f "$temp_dir/$file" "$ROOT/$file"
  done
  echo "Created Odoo $major scaffold in $ROOT. Edit .env.compose host-specific placeholders before running other commands."
}

if [ "${1:-}" = "setup" ]; then
  if [ "$#" -ne 2 ]; then
    echo "Usage: ./.agents/skills/odoo-devenv/odoo-ctl.sh setup <13|13.0|...|20|20.0>" >&2
    exit 1
  fi
  setup_template "$2"
  exit $?
fi

if [ ! -f .env.compose ]; then
  echo "ERROR: .env.compose is missing. Run setup <version> first." >&2
  exit 1
fi
for file in compose.yaml odoo.conf; do
  if [ ! -f "$file" ]; then
    echo "ERROR: $file is missing. Run setup <version> first." >&2
    exit 1
  fi
done

# muat .env.compose ke shell:
set -a
. <(grep -E '^[A-Za-z_][A-Za-z0-9_]*=' .env.compose)
set +a

for key in STACK_NAME STACK_ALIAS PASEO_IP ODOO_HTTP_PORT ODOO_LP_PORT HOST_PROJECT_PATH; do
  value="${!key}"
  case "$value" in
    ""|REPLACE_WITH_*)
      echo "ERROR: set $key in .env.compose before running stack commands." >&2
      exit 1
      ;;
  esac
done

ENV="--env-file .env.compose"
WORKTREE_NAME="$(basename "$ROOT")"
DB_NAME="$WORKTREE_NAME"
DB_USER="${DB_USER:-odoo}"
DB_PASS="${DB_PASSWORD:-odoo}"
ALIAS="${STACK_ALIAS:-odoo-$WORKTREE_NAME}"
PORT="${ODOO_HTTP_PORT:-18269}"
IP="${PASEO_IP:-}"
URL="http://$ALIAS:8069"          # utama: dari dalam ADE
LOCAL="http://127.0.0.1:$PORT"    # dari browser client Windows via SSH tunnel
URLIP="http://$IP:8069"           # dari browser client Windows bila di jaringan VPS/VPN

# jalankan odoo CLI dalam container sementara (bekerja walau service odoo mati):
# Jalankan odoo CLI di container odoo yang sudah jalan (hindari compose run:
# port mapping + ipv4 statis container run bentrok dgn container odoo aktif).
ensure_odoo_up() {
  if ! docker compose $ENV ps --status running --services 2>/dev/null | grep -qx odoo; then
    docker compose $ENV up -d odoo >/dev/null 2>&1
    sleep 3
  fi
}
odoo_cli() {
  ensure_odoo_up
  docker compose $ENV exec -T odoo \
    odoo -c /etc/odoo/odoo.conf --db_host=db --db_user=$DB_USER --db_password=$DB_PASS \
    -d $DB_NAME "$@"
}

banner() {
  echo "        db : $DB_NAME"
  [ -n "$IP" ] && echo "        ip : $IP (internal VPS saja)"
  [ -n "$IP" ] && echo "        ip url : $URLIP  (bisa diklik bila kamu berada di jaringan VPS/VPN)"
  echo "        browser client (Windows): jalankan SSH tunnel"
  echo "          ssh -N -L $PORT:127.0.0.1:$PORT <user>@<vps>"
  echo "          lalu buka $LOCAL"
}

case "$1" in
  dbname)
    echo "$DB_NAME"
    ;;
  start)
    docker compose $ENV up -d
    echo "UP  -> $URL"
    banner
    ;;
  stop)   # stop tanpa hapus data (cepat, lanjutkan besok dgn start)
    docker compose $ENV stop
    echo "STOPPED (data tersimpan)"
    ;;
  down)   # matikan + hapus volume DB (pola hybrid, hemat RAM)
    docker compose $ENV down -v
    echo "DOWN (volume DB dihapus)"
    ;;  
  restart)
    docker compose $ENV restart odoo
    ;;
  status)
    docker compose $ENV ps
    ;;
  init)   # init database dev (sekali, sebelum dipakai pertama kali)
    docker compose $ENV up -d db
    sleep 5
    odoo_cli -i base,web --without-demo=all --stop-after-init
    docker compose $ENV up -d
    echo "INIT OK -> $URL"
    banner
    ;;
  install)  # install addons: ./.agents/skills/odoo-devenv/odoo-ctl.sh install module1,module2
    [ -z "$2" ] && { echo "Usage: ./.agents/skills/odoo-devenv/odoo-ctl.sh install <module1,module2,...>"; exit 1; }
    odoo_cli -i "$2" --stop-after-init
    docker compose $ENV up -d
    echo "INSTALLED '$2' -> $URL"
    ;;
  upgrade)  # upgrade addons: ./.agents/skills/odoo-devenv/odoo-ctl.sh upgrade module1,module2  |  upgrade all
    [ -z "$2" ] && { echo "Usage: ./.agents/skills/odoo-devenv/odoo-ctl.sh upgrade <module1,module2,...|all>"; exit 1; }
    [ "$2" = "all" ] && MODS="all" || MODS="$2"
    odoo_cli -u "$MODS" --stop-after-init
    docker compose $ENV up -d
    echo "UPGRADED '$MODS' -> $URL"
    ;;
  update-list)  # refresh daftar Apps (setelah taruh addon baru di addons path)
    odoo_cli -u base --stop-after-init
    docker compose $ENV up -d
    echo "APPS LIST UPDATED -> $URL"
    ;;
  reset)  # hapus DB & volume, lalu init ulang dari nol
    docker compose $ENV down -v
    "$0" init
    ;;
  logs)
    docker compose $ENV logs -f --tail=100 odoo
    ;;
  *)
    echo "Usage: ./.agents/skills/odoo-devenv/odoo-ctl.sh setup <13|13.0|...|20|20.0>"
    echo "       ./.agents/skills/odoo-devenv/odoo-ctl.sh start|stop|down|restart|status|init|reset|logs|dbname"
    echo "       ./.agents/skills/odoo-devenv/odoo-ctl.sh install <module1,module2>   # install addons"
    echo "       ./.agents/skills/odoo-devenv/odoo-ctl.sh upgrade <module1,module2|all>  # upgrade addons"
    echo "       ./.agents/skills/odoo-devenv/odoo-ctl.sh update-list                 # refresh daftar Apps"
    echo "  URL: $URL | db: $DB_NAME"
    ;;
esac
