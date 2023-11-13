from setuptools import setup, find_packages

setup(
    name='ai-code-reviewer',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'click>=8.0',
        'rich>=12.0',
    ],
    entry_points={
        'console_scripts': [
            'ai-code-reviewer=ai_code_reviewer.main:cli',
        ],
    },
)