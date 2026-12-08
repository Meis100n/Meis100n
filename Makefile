.PHONY: render preview

render:
	python3 scripts/render_profile.py

preview: render
	git --no-pager diff -- README.md
