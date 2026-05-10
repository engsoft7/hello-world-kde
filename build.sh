#!/bin/bash
# ─────────────────────────────────────────────
# Build script — gera hello-world-kde_1.0.deb
# ─────────────────────────────────────────────
set -e

PKG="hello-world-kde"
VERSION="1.0"
BUILD_DIR="$(mktemp -d)/build"

echo "📦 Construindo $PKG v$VERSION..."

mkdir -p "$BUILD_DIR/DEBIAN"
mkdir -p "$BUILD_DIR/usr/bin"
mkdir -p "$BUILD_DIR/usr/share/$PKG"
mkdir -p "$BUILD_DIR/usr/share/applications"
mkdir -p "$BUILD_DIR/usr/share/pixmaps"

cp src/hello_world.py "$BUILD_DIR/usr/share/$PKG/hello_world.py"
cp assets/*.svg       "$BUILD_DIR/usr/share/pixmaps/" 2>/dev/null || true
cp debian/control     "$BUILD_DIR/DEBIAN/control"
cp debian/postinst    "$BUILD_DIR/DEBIAN/postinst"
cp debian/*.desktop   "$BUILD_DIR/usr/share/applications/" 2>/dev/null || true

cat > "$BUILD_DIR/usr/bin/$PKG" << 'EOF'
#!/bin/bash
exec python3 /usr/share/hello-world-kde/hello_world.py "$@"
EOF

chmod 755 "$BUILD_DIR/usr/bin/$PKG"
chmod 755 "$BUILD_DIR/DEBIAN/postinst"

dpkg-deb --build --root-owner-group "$BUILD_DIR" "${PKG}_${VERSION}.deb"

echo "✅ Gerado: ${PKG}_${VERSION}.deb"
