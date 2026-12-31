from setuptools import setup, find_packages

setup(
    name="agentaudit-client",
    version="1.0.6",
    description="Hosted PII checks, alerts, and exportable audit trails for LangChain, CrewAI, and OpenAI agents",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Ty Evans",
    author_email="support@agentaudit.online",
    url="https://agentaudit.online",
    project_urls={
        "Homepage": "https://agentaudit.online",
        "Documentation": "https://agentaudit.online/docs.html",
        "Source": "https://github.com/AspicyKabob/-agentaudit-api",
    },
    license="MIT",
    packages=find_packages(),
    install_requires=[
        "requests>=2.25.0",
    ],
    extras_require={
        "langchain": ["langchain-core>=0.2.0"],
        "openai": ["openai>=1.0.0"],
        "dev": ["pytest>=7.0", "pytest-asyncio>=0.23.0", "black", "mypy", "agentaudit-client[langchain]", "agentaudit-client[openai]"],
    },
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    keywords="ai agents audit compliance langchain openai autogpt crewai pii guardrails mcp monitoring",
)
