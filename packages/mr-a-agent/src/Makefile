.PHONY: run test health platform
run:
	python3 agent.py
test:
	python3 -m py_compile agent.py && python3 agent.py --selftest
health:
	python3 agent.py --health
platform:
	python3 agent.py --platform
