.PHONY: dev tailwind server

# Run both Django and Tailwind together
dev:
	make -j2 server tailwind

# Django dev server
server:
	python manage.py runserver

# Tailwind watcher
tailwind:
	npx tailwindcss -i static/src/input.css -o static/css/output.css --watch
