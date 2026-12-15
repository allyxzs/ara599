.PHONY: test demo grafico serve assets check clean

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara599 demo

grafico:
	./bin/ara599 grafico assets/grafico.svg

serve:
	./bin/ara599 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara599 demo > /dev/null
	./bin/ara599 catalogo --busca saude > /dev/null
	./bin/ara599 grafico /tmp/grafico-599.svg
	diff assets/grafico.svg /tmp/grafico-599.svg

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
