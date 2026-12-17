.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1350 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1350 demo
grafico:
	./bin/ara1350 grafico assets/grafico.svg
serve:
	./bin/ara1350 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1350 grafico /tmp/ara1350-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1350-grafico-check.svg
	./bin/ara1350 demo > /dev/null
	./bin/ara1350 curate exemplo/acervo.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
