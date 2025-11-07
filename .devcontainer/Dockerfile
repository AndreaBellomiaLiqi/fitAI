FROM mcr.microsoft.com/devcontainers/python:3.12

RUN apt-get update && apt-get install -y curl \
    && apt-get clean -y

USER vscode
ENV HOME=/home/vscode
WORKDIR /workspace


RUN curl -sSL https://install.python-poetry.org | python3 -

ENV PATH="/home/vscode/.local/bin:${PATH}"