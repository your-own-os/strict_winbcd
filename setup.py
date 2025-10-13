#!/usr/bin/env python3

from setuptools import setup, find_packages

classif = [
    'Development Status :: 5 - Production/Stable',
    'Intended Audience :: Developers',
    'Programming Language :: Python',
    'Programming Language :: Python :: 3.8',
    'Programming Language :: Python :: 3.9',
    'Topic :: Software Development :: Libraries :: Python Modules',
]

setup(
    name='strict_winbcd',
    version='0.1.0',
    description='Reading and writing Microsoft Windows BCD (Boot Configuration Data) file in a strict manner.',
    author='Fpemud',
    author_email='fpemud@sina.com',
    license='MIT',
    classifiers=classif,
    url='https://gitee.com/your-own-os/strict_winbcd',
    download_url='',
    packages=[
        'strict_winbcd'
    ],
    package_dir={
        'strict_winbcd': 'python3/strict_winbcd'
    },
    package_data={
        'strict_winbcd': ['*'],
    },
    install_requires=[
        'hivex',
    ],
)