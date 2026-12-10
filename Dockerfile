FROM python:3.12-slim
WORKDIR /app
COPY mcp/fundedthisweek_mcp.py /app/mcp/fundedthisweek_mcp.py
ENTRYPOINT ["python3", "/app/mcp/fundedthisweek_mcp.py"]
