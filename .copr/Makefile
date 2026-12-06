# Used by Fedora COPR (build method "make_srpm") to build the source RPM
# straight from this git checkout. Run inside COPR's build chroot.
spec   := packaging/rpm/jinn-blackboard.spec
outdir ?= $(CURDIR)

srpm:
	command -v git >/dev/null || dnf -y install git
	$(eval VERSION := $(shell sed -n 's/^Version:[[:space:]]*//p' $(spec)))
	git config --global --add safe.directory '*'
	mkdir -p $(outdir)
	git archive --format=tar.gz --prefix=jinn-blackboard-$(VERSION)/ \
	    -o $(outdir)/jinn-blackboard-$(VERSION).tar.gz HEAD
	rpmbuild -bs $(spec) --define "_sourcedir $(outdir)" --define "_srcrpmdir $(outdir)"

.PHONY: srpm
