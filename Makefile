# Jinn Blackboard — install / uninstall
#   make install                 # for you only, into ~/.local (no root needed)
#   sudo make install PREFIX=/usr/local
#   make uninstall               # same PREFIX as install
PREFIX  ?= $(HOME)/.local
DESTDIR ?=
BINDIR   = $(DESTDIR)$(PREFIX)/bin
APPDIR   = $(DESTDIR)$(PREFIX)/share/applications
ICONDIR  = $(DESTDIR)$(PREFIX)/share/icons/hicolor/scalable/apps
MANDIR   = $(DESTDIR)$(PREFIX)/share/man/man1

.PHONY: all install uninstall check

all:
	@echo "Nothing to build. Run: make install   (or: make install PREFIX=/usr/local)"

install:
	install -Dm755 jinn-blackboard              $(BINDIR)/jinn-blackboard
	install -Dm644 data/jinn-blackboard.desktop $(APPDIR)/jinn-blackboard.desktop
	install -Dm644 data/jinn-blackboard.svg     $(ICONDIR)/jinn-blackboard.svg
	install -Dm644 data/jinn-blackboard.1       $(MANDIR)/jinn-blackboard.1
ifeq ($(DESTDIR),)
	-gtk-update-icon-cache -q $(PREFIX)/share/icons/hicolor 2>/dev/null
	-update-desktop-database -q $(APPDIR) 2>/dev/null
endif
	@echo "Installed. Start it from your app menu or run: jinn-blackboard"

uninstall:
	rm -f $(BINDIR)/jinn-blackboard $(APPDIR)/jinn-blackboard.desktop $(ICONDIR)/jinn-blackboard.svg $(MANDIR)/jinn-blackboard.1
	@echo "Removed. Your drawings are kept in ~/.local/share/jinn-blackboard (delete it to remove them)."

check:
	python3 -m py_compile jinn-blackboard && echo "syntax OK"
	python3 -c "import gi, cairo; gi.require_version('Gtk', '3.0'); from gi.repository import Gtk; print('GTK', Gtk.get_major_version(), Gtk.get_minor_version(), '/ pycairo', cairo.version, ': OK')"
