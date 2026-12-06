# Used by Fedora COPR (build method "make_srpm") to build the source RPM
# straight from this git checkout. Run inside COPR's build chroot.
SPECFILE := packaging/rpm/jinn-blackboard.spec
outdir ?= $(CURDIR)

srpm:
	command -v git >/dev/null && command -v rpmbuild >/dev/null || dnf -y install git rpm-build
	$(eval VERSION := $(shell sed -n 's/^Version:[[:space:]]*//p' $(SPECFILE)))
	git config --global --add safe.directory '*'
	mkdir -p $(outdir)
	git archive --format=tar.gz --prefix=jinn-blackboard-$(VERSION)/ \
	    -o $(outdir)/jinn-blackboard-$(VERSION).tar.gz HEAD
	rpmbuild -bs $(SPECFILE) --define "_sourcedir $(outdir)" --define "_srcrpmdir $(outdir)"

.PHONY: srpm
