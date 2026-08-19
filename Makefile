.PHONY: install test demo metrics helm-lint helm-template

install:
	python -m pip install -r requirements.txt

test:
	pytest -q

demo:
	python -m controller.demo

metrics:
	uvicorn controller.metrics_api:app --reload --port 9000

helm-lint:
	helm lint helm/agent-platform

helm-template:
	helm template agent-platform helm/agent-platform
