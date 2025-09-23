#!/usr/bin/env python3
# setup.py for PyBCD library

from setuptools import setup, find_packages
import os
import sys

# Read the README file for the long description
with open(os.path.join(os.path.dirname(__file__), 'README'), 'r', encoding='utf-8') as f:
    long_description = f.read()

# Read version from a VERSION file if it exists, otherwise use a default
version = '0.1.0'
try:
    with open(os.path.join(os.path.dirname(__file__), 'VERSION'), 'r', encoding='utf-8') as f:
        version = f.read().strip()
except FileNotFoundError:
    pass

setup(
    name='pybcd',
    version=version,
    description='A Python library for reading and writing Windows BCD (Boot Configuration Data) files',
    long_description=long_description,
    long_description_content_type='text/plain',
    author='Kevin Haroldsen (Kupiakos)',
    author_email='',
    url='',
    license='MIT',
    packages=['pybcd'],
    package_dir={'': 'python3'},
    install_requires=[
        'hivex',
    ],
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Topic :: System :: Boot',
        'Topic :: System :: Operating System Kernels :: Windows',
    ],
    python_requires='>=3.6',
)