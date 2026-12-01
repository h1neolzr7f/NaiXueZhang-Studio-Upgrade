.PHONY: serve test test-js bench docker-up docker-down

serve:
	python3 server.py

test:
	pytest -q
	node tests/standalone_core_test.js

test-js:
	node tests/standalone_core_test.js

bench:
	python3 scripts/bench_core.py

docker-up:
	docker compose up --build -d

docker-down:
	docker compose down
