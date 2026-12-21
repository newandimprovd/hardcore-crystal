#!/bin/bash
# Gets a fresh container ready for Hardcore Crystal work: folders, both clones, RGBDS 1.0.4, the Python packages, PATH, the palette pre-step and a first build.
# usage: bootstrap.sh [check|install]     check (default) only reports; install does every missing step and is safe to rerun.
# The other scripts hard code /home/claude, so HC_HOME may differ from it only for testing this script.
# Env: HC_HOME (default /home/claude), HC_REMOTE (default https://github.com/newandimprovd/hardcore-crystal), HC_SKIP_BUILD=1.
set -u
H=${HC_HOME:-/home/claude}
REMOTE=${HC_REMOTE:-https://github.com/newandimprovd/hardcore-crystal}
WANT_RGBDS=1.0.4
mode=${1:-check}
export PATH=$H/bin:$PATH
ok()   { printf '  ok    %s\n' "$1"; }
miss() { printf '  MISS  %s\n' "$1"; MISSING=$((MISSING + 1)); }
MISSING=0

have_rgbds() { [ "$(rgbasm --version 2>/dev/null | awk '{print $2}')" = "v$WANT_RGBDS" ]; }
have_py()    { python3 -c 'import pyboy, numpy, PIL' 2>/dev/null; }

report() {
  MISSING=0
  [ -d "$H/pokecrystal/.git" ] && ok "working repo $H/pokecrystal on branch $(git -C "$H/pokecrystal" rev-parse --abbrev-ref HEAD) at $(git -C "$H/pokecrystal" rev-parse --short HEAD)" || miss "working repo $H/pokecrystal"
  [ -d "$H/hardcore-crystal/.git" ] && ok "backup clone $H/hardcore-crystal" || miss "backup clone $H/hardcore-crystal"
  have_rgbds && ok "RGBDS $WANT_RGBDS in $H/bin" || miss "RGBDS $WANT_RGBDS (rgbasm --version gives: $(rgbasm --version 2>&1 | head -1))"
  have_py && ok "python packages pyboy, numpy, pillow" || miss "python packages pyboy, numpy, pillow"
  [ -d "$H/scratch" ] && [ -d "$H/deliverables" ] && ok "scratch and deliverables folders" || miss "scratch and deliverables folders"
  grep -qs "$H/bin" ~/.bashrc && ok "PATH line in ~/.bashrc (each new shell still needs: export PATH=$H/bin:\$PATH)" || miss "PATH line in ~/.bashrc"
  [ -f "$H/pokecrystal/pokecrystal11.gbc" ] && ok "pokecrystal11.gbc built ($(stat -c %s "$H/pokecrystal/pokecrystal11.gbc") bytes)" || miss "pokecrystal11.gbc not built yet"
}

install_all() {
  mkdir -p "$H/bin" "$H/scratch" "$H/deliverables" "$H/build"
  if [ ! -d "$H/pokecrystal/.git" ]; then echo ">> cloning the working repo"; git clone -q -b hardcore-crystal "$REMOTE" "$H/pokecrystal" || return 1; fi
  if [ ! -d "$H/hardcore-crystal/.git" ]; then echo ">> cloning the backup repo"; git clone -q "$REMOTE" "$H/hardcore-crystal" || return 1; fi
  for r in pokecrystal hardcore-crystal; do
    git -C "$H/$r" config user.name >/dev/null || git -C "$H/$r" config user.name "Claude"
    git -C "$H/$r" config user.email >/dev/null || git -C "$H/$r" config user.email "noreply@anthropic.com"
  done
  if ! have_rgbds; then
    echo ">> building RGBDS $WANT_RGBDS (about 3 minutes)"
    [ -d "$H/build/rgbds" ] || git clone -q --depth 1 -b "v$WANT_RGBDS" https://github.com/gbdev/rgbds "$H/build/rgbds" || return 1
    build_rgbds() {
      cmake -S "$H/build/rgbds" -B "$H/build/rgbds/build" -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$H/rgbds-install" >/dev/null \
        && cmake --build "$H/build/rgbds/build" -j2 >/dev/null && cmake --install "$H/build/rgbds/build" >/dev/null
    }
    if ! build_rgbds; then
      echo ">> RGBDS build failed, trying to install the build dependencies first"
      apt-get install -y -q bison flex libpng-dev pkg-config cmake >/dev/null 2>&1 || true
      build_rgbds || return 1
    fi
    for t in rgbasm rgblink rgbfix rgbgfx; do ln -sf "$H/rgbds-install/bin/$t" "$H/bin/$t"; done
  fi
  have_py || { echo ">> installing python packages"; pip3 install -q --break-system-packages pyboy numpy pillow || return 1; }
  grep -qs "$H/bin" ~/.bashrc || echo "export PATH=$H/bin:\$PATH" >> ~/.bashrc
  if [ -z "${HC_SKIP_BUILD:-}" ] && [ ! -f "$H/pokecrystal/pokecrystal11.gbc" ]; then
    echo ">> first build (palettes first, then the ROM; about 5 minutes)"
    cd "$H/pokecrystal" || return 1
    make -j2 tools >/dev/null 2>&1 || true
    make -k -j2 $(ls -d gfx/pokemon/*/ | sed 's#/$#/normal.gbcpal#') >/dev/null 2>&1 || true
    make -j2 crystal11 >"$H/scratch/first_build.log" 2>&1 || { tail -5 "$H/scratch/first_build.log"; return 1; }
  fi
}

echo "Hardcore Crystal environment ($H)"
report
if [ "$mode" = install ]; then
  if [ "$MISSING" -gt 0 ]; then install_all || { echo "install failed, see above"; exit 1; }; echo; echo "after install:"; report; fi
  [ "$MISSING" -eq 0 ] && echo "ready" || { echo "$MISSING item(s) still missing"; exit 1; }
else
  [ "$MISSING" -eq 0 ] && echo "ready" || echo "$MISSING item(s) missing: run bootstrap.sh install"
fi
