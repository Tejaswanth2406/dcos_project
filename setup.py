from setuptools import setup, find_packages

setup(
    name="dcos",
    version="1.0.0",
    description="Dimensional Cognitive Operating System — A research-grade AI orchestration framework",
    author="DCOS Project",
    packages=find_packages(),
    python_requires=">=3.11",
    install_requires=[
        "rich>=13.7.0",
    ],
    entry_points={
        "console_scripts": [
            "dcos=main:main",
        ]
    },
)
