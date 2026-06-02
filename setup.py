from setuptools import find_packages, setup

setup(
    name="black-scholes-model",
    version="0.1.0",
    description="A lightweight Black-Scholes option pricing model with greeks and implied volatility.",
    author="NeonicZetsu",
    packages=find_packages(include=["black_scholes_model", "black_scholes_model.*"]),
    python_requires=">=3.8",
    install_requires=[],
    extras_require={
        "dev": ["pytest>=7.0"],
    },
    entry_points={
        "console_scripts": [
            "black-scholes=black_scholes_model.__main__:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
