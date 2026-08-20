from setuptools import setup, find_packages

setup(
    name='wordlist-injector',
    version='1.0.0',
    packages=find_packages(),
    entry_points={
        'console_scripts': [
            'wordlist-injector = wordlist_injector.main:main',
        ],
    },
)