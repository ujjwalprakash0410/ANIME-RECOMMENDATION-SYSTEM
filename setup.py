#setup.py is used to specify the dependencies and metadata for the project. It is used by pip to install the package and its dependencies.
from setuptools import setup, find_packages
with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="anime_recommender",
    version="0.1.0",
    packages=find_packages(),
    install_requires=requirements,
    description="A simple anime recommender system using LLMs and vector databases.",
    author="Ujjwal"
)