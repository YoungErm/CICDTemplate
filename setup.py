"""
CI/CD 模版
"""
from setuptools import find_packages, setup

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="cicdtemplate",
    version="0.1.0",
    author="YangYang",
    author_email="",
    description="CI/CD 模版",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url=None,
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    install_requires=[],
)
