FROM python:3.12-slim
WORKDIR /app
COPY agent.py README.md ARCHITECTURE.md INSTALL.md requirements.txt ./
COPY skills ./skills
ENV MR_A_HOME=/data
VOLUME ["/data"]
EXPOSE 8765
# Localhost-only by default inside compose; access code required
# for any wider bind (server auto-generates one if omitted).
CMD ["python", "agent.py", "--host", "0.0.0.0", "--port", "8765"]
