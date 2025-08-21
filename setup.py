from setuptools import setup, find_packages

setup(
    name="mlpapers-agent",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "fastapi",
        "uvicorn",
        "httpx",
        "sqlite-utils",
        "feedparser",
        "sse-starlette",
        "openai"
    ],
    entry_points={
    "console_scripts": [
        "mlpapers=mlagent.server:run",
    ],
    },
)
