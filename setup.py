#!/usr/bin/env python3
# setup.py for PyBCD library

import os
import sys
from setuptools import setup, find_packages

# check Python's version
if sys.version_info < (3, 8):
    sys.stderr.write('This module requires at least Python 3.8\n')
    sys.exit(1)

classif = [
    'Development Status :: 5 - Production/Stable',
    'Intended Audience :: Developers',
    'License :: OSI Approved :: MIT License',
    'Programming Language :: Python',
    'Programming Language :: Python :: 3.8',
    'Programming Language :: Python :: 3.9',
    'Topic :: Software Development :: Libraries :: Python Modules',
]

setup(
    name='pybcd',
    version='0.1.0',
    description='A Python library for reading and writing Windows BCD (Boot Configuration Data) files',
    author='Fpemud',
    author_email='fpemud@sina.com',
    license='MIT',
    classifiers=classif,
    url='https://gitee.com/your-own-os/pybcd',
    download_url='',
    packages=[
        'pybcd'
    ],
    package_dir={
        'pybcd': 'python3/pybcd'
    },
    package_data={
        'pybcd': ['pybcd/*'],
    },
    install_requires=[
        'hivex',
    ],
)