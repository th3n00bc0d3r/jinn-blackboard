#!/bin/sh
# SPDX-License-Identifier: MIT
# Build and sign the apt repository served from GitHub Pages (gh-pages branch, apt/).
#
#   packaging/apt/build-repo.sh REPO_DIR file.deb [more.deb ...]
#
# REPO_DIR is the apt/ folder of a gh-pages checkout. New .deb files are added to the
# pool (old versions stay), then the indexes are regenerated and signed.
# Needs podman or docker (for apt-ftparchive from Debian) and gpg with the signing key;
# set GNUPGHOME to the key's home and SIGNING_KEY to its fingerprint.
set -eu

[ $# -ge 2 ] || { echo "usage: $0 REPO_DIR file.deb [...]" >&2; exit 2; }
: "${SIGNING_KEY:?set SIGNING_KEY to the signing key fingerprint}"
REPO=$(cd "$1" 2>/dev/null || mkdir -p "$1"; cd "$1" && pwd); shift
SUITE=stable
ARCHES="all amd64 arm64 armhf i386 ppc64el riscv64 s390x"
RUNTIME=$(command -v podman || command -v docker) || { echo "need podman or docker" >&2; exit 1; }

mkdir -p "$REPO/pool/main/j/jinn-blackboard"
for deb in "$@"; do cp -v "$deb" "$REPO/pool/main/j/jinn-blackboard/"; done

# Rootless podman maps container root to you; docker needs the files handed back.
CHOWN=true; case "$RUNTIME" in *docker) CHOWN="chown -R $(id -u):$(id -g) dists";; esac

# The package is Architecture: all, so every binary-* index lists the same packages.
"$RUNTIME" run --rm -v "$REPO:/repo:Z" -w /repo docker.io/library/debian:stable-slim sh -euc "
  apt-get update -qq >/dev/null && apt-get install -y -qq apt-utils >/dev/null
  rm -rf dists && for a in $ARCHES; do
    d=dists/$SUITE/main/binary-\$a; mkdir -p \$d
    apt-ftparchive packages pool > \$d/Packages
    gzip -9nk \$d/Packages
  done
  apt-ftparchive \
    -o APT::FTPArchive::Release::Origin='Jinn Blackboard' \
    -o APT::FTPArchive::Release::Label='Jinn Blackboard' \
    -o APT::FTPArchive::Release::Suite=$SUITE \
    -o APT::FTPArchive::Release::Codename=$SUITE \
    -o APT::FTPArchive::Release::Architectures='$ARCHES' \
    -o APT::FTPArchive::Release::Components=main \
    -o APT::FTPArchive::Release::Description='Jinn Blackboard packages' \
    release dists/$SUITE > /tmp/Release && mv /tmp/Release dists/$SUITE/Release
  $CHOWN"

cd "$REPO/dists/$SUITE"
rm -f InRelease Release.gpg
gpg --batch --yes --digest-algo SHA512 -u "$SIGNING_KEY" --clearsign -o InRelease Release
gpg --batch --yes --digest-algo SHA512 -u "$SIGNING_KEY" -abs -o Release.gpg Release
gpg --export "$SIGNING_KEY" > "$REPO/jinn-blackboard.gpg"
gpg --armor --export "$SIGNING_KEY" > "$REPO/jinn-blackboard.asc"
echo "apt repository ready in $REPO"
