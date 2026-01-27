#!/usr/bin/env python
"""Setup script for Mayo Manifold Machine (M³)."""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README for long description
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

# Read requirements
requirements = (this_directory / "requirements.txt").read_text(encoding="utf-8")
install_requires = [line.strip() for line in requirements.splitlines() if line.strip() and not line.startswith("#")]

setup(
    name="mayo-manifold-machine",
    version="0.1.0",
    author="Mac Mayo",
    author_email="macmayo1993@example.com",
    description="Experimental validation of k* ≈ 0.721 in quantum measurement and information theory",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/MacMayo1993/mayo-manifold-machine",
    project_urls={
        "Bug Tracker": "https://github.com/MacMayo1993/mayo-manifold-machine/issues",
        "Documentation": "https://github.com/MacMayo1993/mayo-manifold-machine/docs",
        "Source Code": "https://github.com/MacMayo1993/mayo-manifold-machine",
    },
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Physics",
        "Topic :: Scientific/Engineering :: Mathematics",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.9",
    install_requires=install_requires,
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "isort>=5.12.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
            "pre-commit>=3.0.0",
        ],
        "docs": [
            "sphinx>=6.0.0",
            "sphinx-rtd-theme>=1.2.0",
            "myst-parser>=1.0.0",
        ],
        "notebook": [
            "jupyter>=1.0.0",
            "jupyterlab>=4.0.0",
            "ipywidgets>=8.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "m3=mayo_manifold.cli:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords=[
        "quantum",
        "measurement",
        "information theory",
        "k-star",
        "manifold",
        "physics",
        "simulation",
    ],
)
