from setuptools import setup, find_packages

setup(
    name="kdp-ad-spend-tracker-cli",
    version="0.1.0",
    description="CLI tool for KDP ad spend tracking, ACoS computation, and break-even bids",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "kdp-ad-tracker=kdp_ad_spend:main",
        ]
    },
    python_requires=">=3.8",
)