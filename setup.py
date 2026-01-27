from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="mayo-manifold",
    version="0.1.0",
    author="Mac Mayo",
    author_email="macmarlins@gmail.com",
    description="Computing the Mayo constant k* in quantum measurement and information theory",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/macmayo/mayo-manifold-machine",
    project_urls={
        "Bug Tracker": "https://github.com/macmayo/mayo-manifold-machine/issues",
        "Documentation": "https://mayo-manifold.readthedocs.io",
        "Source": "https://github.com/macmayo/mayo-manifold-machine",
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Physics",
        "Topic :: Scientific/Engineering :: Information Analysis",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.20.0",
        "scipy>=1.7.0",
        "matplotlib>=3.3.0",
        "pandas>=1.3.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
            "black>=21.0",
            "flake8>=3.9",
            "mypy>=0.910",
        ],
        "docs": [
            "sphinx>=4.0",
            "sphinx-rtd-theme>=1.0",
            "nbsphinx>=0.8",
        ],
        "quantum": [
            "qutip>=4.6.0",
        ],
        "changepoint": [
            "ruptures>=1.1.0",
        ],
    },
)
